# Maintainer: ludvick-btw
pkgname=puddletag-lock-layout
pkgver=0.5
pkgrel=1
pkgdesc="puddletag plugin: hide the panels' title bars (Lock Layout) at every start"
arch=('any')
url="https://github.com/ludvick-btw/puddletag-lock-layout"
license=('GPL-3.0-or-later')
depends=('puddletag' 'python')
source=('info' '__init__.py')
sha256sums=('SKIP' 'SKIP')

package() {
  local site
  site=$(python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
  install -Dm644 info        "$pkgdir$site/puddlestuff/plugins/lock_layout/info"
  install -Dm644 __init__.py "$pkgdir$site/puddlestuff/plugins/lock_layout/__init__.py"
}
