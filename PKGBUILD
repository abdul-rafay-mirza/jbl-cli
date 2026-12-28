pkgname=jbl-cli
pkgver=1.0.0
pkgrel=3
pkgdesc="Switch JBL Tune 255NC noise control modes from the command line"
arch=('any')
license=('unknown')
depends=('python' 'python-bleak' 'bluez')
source=('jbl_cli.py' 'jbl.fish')
sha256sums=('d3cea8ac5d07e653f7d323a97836929b910dcd14ed9b4b010635aff04e74102e'
            '09bb3e96f0951fdba84e864f2ccba64ab961413c6130330056fb446330d61b5b')

package() {
    install -Dm755 "$srcdir/jbl_cli.py" "$pkgdir/usr/bin/jbl"
    install -Dm644 "$srcdir/jbl.fish" "$pkgdir/usr/share/fish/vendor_completions.d/jbl.fish"
}
