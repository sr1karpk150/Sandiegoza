// Accessible section-tab navigation for browsers and Node.js-compatible testing.

function initSectionTabs(containerId) {
  var root = document.getElementById(containerId);
  if (!root) throw new Error('Tab container not found: ' + containerId);

  var tabs = Array.prototype.slice.call(root.querySelectorAll('[role="tab"]'));
  var panels = Array.prototype.slice.call(root.querySelectorAll('[role="tabpanel"]'));
  if (!tabs.length) throw new Error('No tabs found in: ' + containerId);

  function activate(tab, updateHash, moveFocus) {
    var panelId = tab.getAttribute('aria-controls');
    tabs.forEach(function (candidate) {
      var selected = candidate === tab;
      candidate.setAttribute('aria-selected', selected ? 'true' : 'false');
      candidate.tabIndex = selected ? 0 : -1;
    });
    panels.forEach(function (panel) {
      panel.hidden = panel.id !== panelId;
    });
    if (moveFocus) tab.focus();
    if (updateHash && typeof history !== 'undefined' && history.replaceState) {
      history.replaceState(null, '', '#' + panelId);
    }
    if (typeof CustomEvent !== 'undefined') {
      root.dispatchEvent(new CustomEvent('travelplan:tabchange', {
        detail: { panelId: panelId, tabId: tab.id },
      }));
    }
  }

  tabs.forEach(function (tab, index) {
    tab.addEventListener('click', function () {
      activate(tab, true, false);
    });
    tab.addEventListener('keydown', function (event) {
      var targetIndex = null;
      if (event.key === 'ArrowRight' || event.key === 'ArrowDown') {
        targetIndex = (index + 1) % tabs.length;
      } else if (event.key === 'ArrowLeft' || event.key === 'ArrowUp') {
        targetIndex = (index - 1 + tabs.length) % tabs.length;
      } else if (event.key === 'Home') {
        targetIndex = 0;
      } else if (event.key === 'End') {
        targetIndex = tabs.length - 1;
      }
      if (targetIndex !== null) {
        event.preventDefault();
        activate(tabs[targetIndex], true, true);
      }
    });
  });

  var hashId = typeof location !== 'undefined' ? location.hash.slice(1) : '';
  var initial = tabs.find(function (tab) {
    return tab.getAttribute('aria-controls') === hashId;
  }) || tabs.find(function (tab) {
    return tab.getAttribute('aria-selected') === 'true';
  }) || tabs[0];

  activate(initial, false, false);
  return { activate: activate };
}

if (typeof module !== 'undefined' && module.exports) {
  module.exports = { initSectionTabs: initSectionTabs };
}
