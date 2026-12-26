pkgname=jbl-mode
pkgver=1.0.0
pkgrel=2
pkgdesc="Switch JBL Tune 255NC noise control modes from the command line"
arch=('any')
license=('unknown')
depends=('python' 'python-bleak' 'bluez')
source=('jbl_mode.py' 'jbl.fish')
sha256sums=('SKIP' 'SKIP')

package() {
    install -Dm755 "$srcdir/jbl_mode.py" "$pkgdir/usr/bin/jbl"
    install -Dm644 "$srcdir/jbl.fish" "$pkgdir/usr/share/fish/vendor_completions.d/jbl.fish"
}
