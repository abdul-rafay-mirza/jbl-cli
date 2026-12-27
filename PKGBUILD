pkgname=jbl-cli
pkgver=1.0.0
pkgrel=2
pkgdesc="Switch JBL Tune 255NC noise control modes from the command line"
arch=('any')
license=('unknown')
depends=('python' 'python-bleak' 'bluez')
source=('jbl_cli.py' 'jbl.fish')
sha256sums=('cc4792b191059dca31a6a52bc4414633c6e674cb5fd64b7f84289d73295d543b'
            'd8407a943994e25428fb0c087afee0492ffecc629e4b84965914a3d3a8f0dc1b')

package() {
    install -Dm755 "$srcdir/jbl_cli.py" "$pkgdir/usr/bin/jbl"
    install -Dm644 "$srcdir/jbl.fish" "$pkgdir/usr/share/fish/vendor_completions.d/jbl.fish"
}
