# Maintainer: Tomasz 'Ludvick' Niedzielski <ludvick0@gmail.com>
pkgname=puddletag-lock-layout-git
_name=puddletag-lock-layout
pkgver=0
pkgrel=1
pkgdesc="puddletag plugin: lock the window layout at start (hidden panel title bars, panels can't move)"
arch=('any')
url="https://github.com/ludvick-btw/$_name"
license=('GPL-3.0-or-later')
depends=('puddletag' 'python')
makedepends=('git')
provides=("$_name")
conflicts=("$_name")
source=("git+$url.git")
sha256sums=('SKIP')

pkgver() {
  cd "$_name"
  printf "%s.r%s.g%s" "$(grep -Po '^version = \K.*' info)" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

package() {
  cd "$_name"
  local site dest
  site=$(python -c 'import sysconfig; print(sysconfig.get_paths()["purelib"])')
  dest="$pkgdir$site/puddlestuff/plugins/lock_layout"
  install -Dm644 info __init__.py -t "$dest"
  install -Dm644 translations/*.qm -t "$dest/translations"
  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
