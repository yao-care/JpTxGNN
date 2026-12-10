/* SMART on FHIR 使用量事件（2026-12-10 起，30 站同一份）。
 * 只送 FHIR 伺服器的主機名稱（例 launch.smarthealthit.org、fhir.某醫院.org）、
 * 它是不是已知的測試環境、啟動成功或失敗、用藥筆數與對到的筆數。
 * 不送病人資料、藥名、完整網址、query string 或錯誤訊息。
 *
 * 事件：
 *   smart_launch_error  launch.html 授權流程失敗
 *   smart_app_ready     app.html 授權成功、讀完病人用藥
 *   smart_app_error     app.html 初始化失敗
 * 參數：fhir_host、fhir_env（smart_sandbox／vendor_sandbox／other／missing）、
 *       error_stage、med_count、matched_count
 */
(function () {
  'use strict';

  var SMART_SANDBOX = ['smarthealthit.org'];
  var VENDOR_SANDBOX = [
    'fhir.epic.com', 'fhir-ehr-code.cerner.com', 'fhir-open.cerner.com',
    'fhir-ehr.cerner.com', 'hapi.fhir.org', 'server.fire.ly',
    'localhost', '127.0.0.1'
  ];

  function hostMatches(host, list) {
    return list.some(function (item) {
      return host === item || host.slice(-(item.length + 1)) === '.' + item;
    });
  }

  function hostOf(url) {
    if (!url) return '';
    try {
      return new URL(String(url)).hostname.toLowerCase();
    } catch (_) {
      return '';
    }
  }

  function envOf(host) {
    if (!host) return 'missing';
    if (hostMatches(host, SMART_SANDBOX)) return 'smart_sandbox';
    if (hostMatches(host, VENDOR_SANDBOX) || host.indexOf('sandbox') !== -1) return 'vendor_sandbox';
    return 'other';
  }

  function issFromLocation() {
    try {
      return new URLSearchParams(window.location.search).get('iss') || '';
    } catch (_) {
      return '';
    }
  }

  function send(eventName, params, retried) {
    try {
      var track = window.txgnnTrack || window.twtxgnnTrack;
      if (typeof track === 'function') {
        track(eventName, params);
        return;
      }
      /* analytics.js 是 defer 載入；還沒跑完就等 DOMContentLoaded 再送一次，
         不然事件會排在 GA config 之前而被丟掉 */
      if (!retried && document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', function () {
          send(eventName, params, true);
        });
        return;
      }
      window.dataLayer = window.dataLayer || [];
      window.gtag = window.gtag || function () { window.dataLayer.push(arguments); };
      var config = window.TXGNN_ANALYTICS || window.TWTXGNN_ANALYTICS || {};
      params.content_group = config.contentGroup || 'TwTxGNN';
      window.gtag('event', eventName, params);
    } catch (_) {
      /* 量測失敗不能影響 App */
    }
  }

  /* serverUrl：FHIR 伺服器網址；沒給時用網址列的 iss 參數（launch.html） */
  window.txgnnSmartTrack = function (eventName, serverUrl, extra) {
    var host = hostOf(serverUrl || issFromLocation());
    var params = { fhir_host: host || undefined, fhir_env: envOf(host) };
    Object.keys(extra || {}).forEach(function (key) {
      params[key] = extra[key];
    });
    send(eventName, params);
  };
})();
