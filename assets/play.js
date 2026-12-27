/* Play link switch: the ONE place the Google Play link lives.
 * Every element with [data-play] becomes a link to PLAY_URL.
 * The link carries both tag formats, so the source shows up everywhere:
 *   - utm_source=site                -> the page URL tag (Play Console "UTM" acquisition report)
 *   - referrer=utm_source%3Dsite...  -> the install referrer (Google Analytics for Firebase in the app) */
const PLAY_URL = 'https://play.google.com/store/apps/details?id=com.matrabhed.graspwell&utm_source=site';
// Used when the visitor arrived on this page without utm_* tags of their own.
const DEFAULT_REF = 'utm_source=site&utm_medium=landing';

(function () {
  // If the visitor came with utm_* tags (for example from a post), pass those on to Play instead.
  const own = [...new URLSearchParams(location.search)].filter(([k]) => k.startsWith('utm_')).map(([k, v]) => k + '=' + v).join('&');
  const url = PLAY_URL + '&referrer=' + encodeURIComponent(own || DEFAULT_REF);
  document.querySelectorAll('[data-play]').forEach((a) => {
    a.href = url;
    a.rel = 'noopener';
  });
})();
