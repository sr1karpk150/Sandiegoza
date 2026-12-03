// Leaflet map engine. Pure functions can be unit-tested.
// initTravelMap requires a browser and Leaflet (L). The file supports browsers and Node.js.

// Escape HTML to prevent XSS.
function escapeHTML(s) {
  return String(s)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

// Build a mobile navigation link. iOS uses an Apple Maps HTTPS link; other
// platforms use the geo: scheme. Pass navigator.userAgent when available.
function buildNavLink(lat, lng, label, ua) {
  if (ua && /iPhone|iPad|iPod/.test(ua)) {
    return 'https://maps.apple.com/?ll=' + lat + ',' + lng + '&q=' + encodeURIComponent(label);
  }
  return 'geo:' + lat + ',' + lng + '?q=' + lat + ',' + lng + '(' + encodeURIComponent(label) + ')';
}

// Build a deterministic Google Search URL and safe new-tab anchor for a place.
// These links are ordinary searches, not official actionLink values or live-data claims.
function buildGoogleSearchLink(placeName) {
  return 'https://www.google.com/search?q=' + encodeURIComponent(String(placeName));
}

function googleSearchAnchorHTML(placeName, label) {
  return '<a class="google-search-link" href="' + buildGoogleSearchLink(placeName)
    + '" target="_blank" rel="noopener noreferrer">'
    + escapeHTML(label || 'Search on Google') + '</a>';
}

// Build keyless point-location links using published Amap and Google Maps URI formats.
// These are not page-contract actionLink values and make no live-data claim.
// For locations in China, return Amap only. Elsewhere, return Google Maps and Amap.
// Input coordinates must be WGS-84.
function buildMapAppLinks(lat, lng, label) {
  var amap = {
    label: 'Amap Maps',
    url: 'https://uri.amap.com/marker?position=' + lng + ',' + lat
      + '&name=' + encodeURIComponent(label)
      + '&coordinate=wgs84&callnative=1&src=travel-plan-viz',
  };
  var google = {
    label: 'Google Maps',
    url: 'https://www.google.com/maps/search/?api=1&query=' + encodeURIComponent(lat + ',' + lng),
  };
  return isInChinaBBox(lat, lng) ? [amap] : [google, amap];
}

// GCJ-02 to WGS-84 conversion.
// Amap and Tencent return GCJ-02 coordinates, which can be displaced by hundreds
// of meters on WGS-84 OpenStreetMap tiles. Coordinates outside China pass through.
var GCJ_A = 6378245.0;
var GCJ_EE = 0.00669342162296594323;

function isInChinaBBox(lat, lng) {
  return lng >= 72.004 && lng <= 137.8347 && lat >= 0.8293 && lat <= 55.8271;
}

function gcjTransformLat(x, y) {
  var ret = -100.0 + 2.0 * x + 3.0 * y + 0.2 * y * y + 0.1 * x * y + 0.2 * Math.sqrt(Math.abs(x));
  ret += (20.0 * Math.sin(6.0 * x * Math.PI) + 20.0 * Math.sin(2.0 * x * Math.PI)) * 2.0 / 3.0;
  ret += (20.0 * Math.sin(y * Math.PI) + 40.0 * Math.sin(y / 3.0 * Math.PI)) * 2.0 / 3.0;
  ret += (160.0 * Math.sin(y / 12.0 * Math.PI) + 320.0 * Math.sin(y * Math.PI / 30.0)) * 2.0 / 3.0;
  return ret;
}

function gcjTransformLng(x, y) {
  var ret = 300.0 + x + 2.0 * y + 0.1 * x * x + 0.1 * x * y + 0.1 * Math.sqrt(Math.abs(x));
  ret += (20.0 * Math.sin(6.0 * x * Math.PI) + 20.0 * Math.sin(2.0 * x * Math.PI)) * 2.0 / 3.0;
  ret += (20.0 * Math.sin(x * Math.PI) + 40.0 * Math.sin(x / 3.0 * Math.PI)) * 2.0 / 3.0;
  ret += (150.0 * Math.sin(x / 12.0 * Math.PI) + 300.0 * Math.sin(x / 30.0 * Math.PI)) * 2.0 / 3.0;
  return ret;
}

function gcj02ToWgs84(lat, lng) {
  if (!isInChinaBBox(lat, lng)) return { lat: lat, lng: lng };
  var dLat = gcjTransformLat(lng - 105.0, lat - 35.0);
  var dLng = gcjTransformLng(lng - 105.0, lat - 35.0);
  var radLat = lat / 180.0 * Math.PI;
  var magic = Math.sin(radLat);
  magic = 1 - GCJ_EE * magic * magic;
  var sqrtMagic = Math.sqrt(magic);
  dLat = (dLat * 180.0) / ((GCJ_A * (1 - GCJ_EE)) / (magic * sqrtMagic) * Math.PI);
  dLng = (dLng * 180.0) / (GCJ_A / sqrtMagic * Math.cos(radLat) * Math.PI);
  return { lat: lat - dLat, lng: lng - dLng };
}

// Extract ordered [lat, lng] pairs for the route line.
function routeCoordinates(points) {
  return points.map(function (p) { return [p.lat, p.lng]; });
}

// Initialize numbered markers, an ordered dashed route, and popups with location,
// time, and navigation links. Points must be in itinerary order and use WGS-84.
// opts may provide an alternate tileUrl and attribution.
function initTravelMap(elementId, points, opts) {
  opts = opts || {};
  var map = L.map(elementId);
  L.tileLayer(opts.tileUrl || 'https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', {
    attribution: opts.attribution || '© OpenStreetMap contributors',
    maxZoom: 19,
  }).addTo(map);

  var ua = (typeof navigator !== 'undefined' && navigator.userAgent) || '';
  points.forEach(function (p, i) {
    var icon = L.divIcon({
      className: 'route-pin',
      html: '<span class="route-pin__num">' + (i + 1) + '</span>',
      iconSize: [28, 28],
      iconAnchor: [14, 14],
    });
    var navLinks = [{ label: 'Navigate', url: buildNavLink(p.lat, p.lng, p.name, ua) }]
      .concat(buildMapAppLinks(p.lat, p.lng, p.name));
    L.marker([p.lat, p.lng], { icon: icon }).addTo(map).bindPopup(
      '<b>' + (i + 1) + '. ' + escapeHTML(p.name) + '</b><br>'
      + (p.time ? escapeHTML(p.time) + '<br>' : '')
      + navLinks.map(function (l) {
          return '<a href="' + l.url + '" target="_blank" rel="noopener noreferrer">' + escapeHTML(l.label) + '</a>';
        }).join(' · ')
      + '<br>' + googleSearchAnchorHTML(p.name)
    );
  });

  var coords = routeCoordinates(points);
  if (coords.length > 1) {
    L.polyline(coords, { dashArray: '6 8', weight: 2 }).addTo(map);
  }
  map.fitBounds(coords.length ? coords : [[0, 0]], { padding: [30, 30] });
  return map;
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = {
    buildNavLink: buildNavLink,
    buildGoogleSearchLink: buildGoogleSearchLink,
    googleSearchAnchorHTML: googleSearchAnchorHTML,
    buildMapAppLinks: buildMapAppLinks,
    routeCoordinates: routeCoordinates,
    gcj02ToWgs84: gcj02ToWgs84,
    initTravelMap: initTravelMap,
  };
}
