// On the page of an address that has moved: go on at once, and take the part after # along. Without this script the page goes on by itself after a second.
'use strict';
{ const to = new URL(document.querySelector('link[rel=canonical]').href); if (location.search) to.search = location.search; if (location.hash) to.hash = location.hash; location.replace(to); }
