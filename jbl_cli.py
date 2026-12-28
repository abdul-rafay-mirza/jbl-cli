#!/usr/bin/python
"""Control JBL Tune 255NC sound modes from the command line.

  jbl connect     search and connect (stays connected in the background)
  jbl status      show connection and current mode
  jbl nc          noise cancelling
  jbl aa          Ambient Aware
  jbl tt          TalkThru
  jbl off         Ambient Sound Control off
  jbl disconnect  disconnect and stop the background process
  jbl --help      show this help
"""
import asyncio
import os
import socket
import subprocess
import sys

WRITE = "65786365-6c70-6f69-6e74-2e636f6d0002"
NOTIFY = "65786365-6c70-6f69-6e74-2e636f6d0001"
COMMANDS = {
    "status":   "aa910111",
    "anc":      "aa910710010102000300",
    "ambient":  "aa910710010002010300",
    "talkthru": "aa910710010002000301",
    "off":      "aa910710010002000300",
}
ALIASES = {"nc": "anc", "aa": "ambient", "tt": "talkthru"}
ADDRESS = ("127.0.0.1", 52555)


def ask(command, timeout=8):
    """Send a command to the background process. None if it isn't running."""
    try:
        with socket.create_connection(ADDRESS, timeout=1) as s:
            s.settimeout(timeout)
            s.sendall((command + "\n").encode())
            return s.makefile().readline().strip() or None
    except OSError:
        return None


async def serve():
    """The background process: hold the BLE link and answer local requests."""
    from bleak import BleakClient, BleakScanner

    device = await BleakScanner.find_device_by_filter(
        lambda d, adv: "255NC" in (adv.local_name or d.name or ""), timeout=15)
    if device is None:
        sys.exit(1)
    stop, lock, reply = asyncio.Event(), asyncio.Lock(), asyncio.Queue()

    def notified(_, data):
        data = bytes(data)
        if data[:2] == b"\xaa\x91" and len(data) >= 10 and data[3] == 0x12:
            names = ("Noise cancelling", "Ambient Aware", "TalkThru")
            on = [n for n, v in zip(names, (data[5], data[7], data[9])) if v]
            reply.put_nowait(on[0] if on else "Off")

    async with BleakClient(device, disconnected_callback=lambda _: stop.set()) as client:
        await client.start_notify(NOTIFY, notified)

        async def write(name):
            await client.write_gatt_char(WRITE, bytes.fromhex(COMMANDS[name]), response=True)

        async def handle(reader, writer):
            command = (await reader.readline()).decode().strip()
            async with lock:
                try:
                    if command == "disconnect":
                        answer = "Disconnected."
                        stop.set()
                    elif command in COMMANDS:
                        if command != "status":
                            await write(command)
                            await asyncio.sleep(0.3)
                        while not reply.empty():
                            reply.get_nowait()
                        await write("status")
                        answer = "Connected. Mode: " + await asyncio.wait_for(reply.get(), 3)
                    else:
                        answer = "Unknown command."
                except Exception as error:
                    answer = f"Failed: {error or type(error).__name__}"
            writer.write((answer + "\n").encode())
            await writer.drain()
            writer.close()

        async with await asyncio.start_server(handle, *ADDRESS):
            await stop.wait()
            await asyncio.sleep(0.2)


def connect():
    if ask("status"):
        print("Already connected.")
        return
    print("Searching...")
    options = ({"creationflags": subprocess.CREATE_NO_WINDOW} if os.name == "nt"
               else {"start_new_session": True})
    process = subprocess.Popen([sys.executable, os.path.abspath(__file__), "--serve"],
                               stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                               stderr=subprocess.DEVNULL, **options)
    for _ in range(60):
        answer = ask("status")
        if answer:
            print(answer)
            return
        if process.poll() is not None:
            break
        try:
            process.wait(0.5)
        except subprocess.TimeoutExpired:
            pass
    if process.poll() is None:
        process.kill()
    sys.exit("Couldn't connect. Open the case and try again.")


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else "--help"
    if command == "--serve":
        asyncio.run(serve())
    elif command == "connect":
        connect()
    elif command in ALIASES or command in ("status", "off", "disconnect"):
        print(ask(ALIASES.get(command, command)) or "Not connected. Run: jbl connect")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
