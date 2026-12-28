# jbl-cli

Switch noise control modes on **JBL Tune 255NC** earbuds from the Linux terminal.

Unofficial project, not affiliated with JBL or Harman.

## Install (Arch Linux)

Put `PKGBUILD`, `jbl_cli.py` and `jbl.fish` in one directory, then run:

```sh
makepkg -si
```

Dependencies (`python`, `python-bleak`, `bluez`) are installed by pacman.

Make sure Bluetooth is running:

```sh
sudo systemctl enable --now bluetooth
```

## Uninstall (Arch Linux)

Using yay

```
yay -Rns jbl-cli
```

Using paru

```
paru -Rns jbl-cli
```

## Usage

```sh
jbl connect      # search and connect
jbl status       # connection and current mode
jbl nc           # noise cancelling
jbl aa           # Ambient Aware
jbl tt           # TalkThru
jbl off          # Ambient Sound Control off
jbl disconnect   # disconnect and stop the background process
jbl --help       # help
```

`jbl connect` leaves a background process connected, so other commands don't rescan. Run it again after a reboot or if the earbuds drop.

The fish shell gets tab completion automatically.

## Desktop app

[`jbl-gui`](https://github.com/abdul-rafay-mirza/jbl-switcher/blob/main/linux/PKGBUILD) is a Qt front end that depends on this package. It talks to the same background process.

## Troubleshooting

- **Couldn't connect:** open the case and retry. Close the JBL app on your phone or turn its Bluetooth off.
- **Still not found:** the earbuds may not advertise while already connected for audio. Try `bluetoothctl disconnect <address>`, then `jbl connect`.

## How it works

Commands are sent over Bluetooth LE. The background process listens only on `127.0.0.1:52555`; any local user or program can send it mode commands.

| | UUID |
|---|---|
| Write | `65786365-6c70-6f69-6e74-2e636f6d0002` |
| Notify | `65786365-6c70-6f69-6e74-2e636f6d0001` |

| Action | Bytes |
|---|---|
| Read mode | `aa 91 01 11` |
| ANC | `aa 91 07 10 01 01 02 00 03 00` |
| Ambient Aware | `aa 91 07 10 01 00 02 01 03 00` |
| TalkThru | `aa 91 07 10 01 00 02 00 03 01` |
| Off | `aa 91 07 10 01 00 02 00 03 00` |

## Status

The protocol was captured from one pair of earbuds, except the Off command, which is inferred from the others and not yet tested. Other JBL models are untested.
