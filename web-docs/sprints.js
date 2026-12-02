(function () {
  var root = document.getElementById("sprints-app");
  if (!root) return;

  var data = null;

  function esc(value) {
    return String(value == null ? "" : value)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function hex(value) {
    return /^#[0-9a-fA-F]{3,8}$/.test(value || "") ? value : "";
  }

  function groupVars(groupId) {
    var group = (data.tagGroups || {})[groupId] || {};
    return (
      "--chip:" + hex(group.color) +
      ";--chip-soft:" + hex(group.soft) +
      ";--chip-ink:" + hex(group.ink)
    );
  }

  function checkIcon(done) {
    return (
      '<svg class="check-control' + (done ? " is-done" : " is-open") +
      '" viewBox="0 0 20 20" aria-hidden="true" focusable="false">' +
      '<rect class="check-box" x="1.5" y="1.5" width="17" height="17" rx="3.5"></rect>' +
      '<path class="check-mark" d="M5.2 10.3 8.3 13.4 14.8 6.6"></path>' +
      "</svg>"
    );
  }

  function chip(tag) {
    return (
      '<span class="chip" style="' + groupVars(tag.group) + '">' +
      esc(tag.label) +
      "</span>"
    );
  }

  function factGrid(facts) {
    return (
      '<div class="fact-grid">' +
      (facts || []).map(function (group) {
        return (
          '<section class="fact-group"><h3>' + esc(group.group) + "</h3><dl>" +
          (group.items || []).map(function (row) {
            return "<div><dt>" + esc(row.label) + "</dt><dd>" + esc(row.value) + "</dd></div>";
          }).join("") +
          "</dl></section>"
        );
      }).join("") +
      "</div>"
    );
  }

  function legend() {
    var groups = data.tagGroups || {};
    var keys = Object.keys(groups);
    return (
      '<section class="meta-board" aria-label="Tag color metadata">' +
      '<div class="meta-board-head">' +
      "<h2>Tag colors</h2>" +
      "<p>Saved in <code>" + esc(data.store || "metadata.json") + "</code>. " +
      "Tags in one group use that group’s color. Updated " + esc(data.updated || "") + ".</p>" +
      "</div>" +
      '<div class="meta-groups">' +
      keys.map(function (key) {
        var group = groups[key];
        return (
          '<article class="meta-group" style="' + groupVars(key) + '">' +
          '<header class="meta-group-head">' +
          '<span class="swatch" style="' + groupVars(key) + '" aria-hidden="true"></span>' +
          "<div><h3>" + esc(group.label || key) + "</h3>" +
          '<p class="meta-hex"><code>' + esc(group.color || "") + "</code></p></div>" +
          "</header>" +
          "<p>" + esc(group.summary || "") + "</p>" +
          '<div class="chip-row">' +
          (group.tags || []).map(function (label) {
            return chip({ label: label, group: key });
          }).join("") +
          "</div></article>"
        );
      }).join("") +
      "</div></section>"
    );
  }

  function card(item) {
    var done = !!item.completed;
    var state = done ? "Done" : "Open";
    var stateText = done ? "Completed" : "Not completed";
    var tags = item.tags || [];
    var acceptance = item.acceptance || [];
    var fields = item.fields || [];
    return (
      '<article class="sprint-card' + (done ? " is-done" : " is-open") + '">' +
      "<details>" +
      "<summary>" +
      checkIcon(done) +
      '<span class="vh">' + stateText + ". </span>" +
      '<span class="task-name">' + esc(item.name) + "</span>" +
      '<span class="task-state">' + state + "</span>" +
      '<span class="chevron" aria-hidden="true"></span>' +
      "</summary>" +
      '<div class="sprint-detail">' +
      '<div class="detail-block"><h4>Details</h4><p>' + esc(item.details) + "</p>" +
      (fields.length ? factGrid(fields) : "") +
      (tags.length
        ? '<h4>Tags</h4><div class="chip-row">' + tags.map(chip).join("") + "</div>"
        : "") +
      "</div>" +
      '<div class="detail-block"><h4>Acceptance criteria</h4><ul class="accept-list">' +
      acceptance.map(function (criterion) {
        var met = !!criterion.met;
        return (
          '<li class="' + (met ? "is-done" : "is-open") + '">' +
          checkIcon(met) +
          "<span>" + esc(criterion.text) + "</span></li>"
        );
      }).join("") +
      "</ul></div></div></details></article>"
    );
  }

  function panel(sprint, index) {
    var items = sprint.items || [];
    var bySection = {};
    items.forEach(function (item) {
      var key = item.section || "Items";
      if (!bySection[key]) bySection[key] = [];
      bySection[key].push(item);
    });
    var order = sprint.sections && sprint.sections.length ? sprint.sections : Object.keys(bySection);
    var body = order.map(function (name) {
      var group = bySection[name] || [];
      if (!group.length) return "";
      var done = group.filter(function (item) { return item.completed; }).length;
      return (
        '<h3 class="sprint-section-title">' + esc(name) +
        ' <span class="count">' + done + "/" + group.length + "</span></h3>" +
        group.map(card).join("")
      );
    }).join("");
    var selected = index === 0;
    return (
      '<div role="tabpanel" id="sprint-panel-' + esc(sprint.id) +
      '" aria-labelledby="sprint-tab-' + esc(sprint.id) + '"' +
      (selected ? "" : " hidden") + ">" +
      "<h2>" + esc(sprint.title || sprint.name) + "</h2>" +
      '<p class="sprint-goal">' + esc(sprint.goal || "") + "</p>" +
      factGrid(sprint.facts) +
      body +
      "</div>"
    );
  }

  function render(json) {
    data = json;
    var sprints = data.sprints || [];
    var tabs = sprints.map(function (sprint, index) {
      var items = sprint.items || [];
      var done = items.filter(function (item) { return item.completed; }).length;
      var selected = index === 0 ? "true" : "false";
      return (
        '<button type="button" role="tab" id="sprint-tab-' + esc(sprint.id) +
        '" aria-selected="' + selected + '" aria-controls="sprint-panel-' + esc(sprint.id) + '">' +
        esc(sprint.name) + ' <span class="count">' + done + "/" + items.length + "</span></button>"
      );
    }).join("");
    root.innerHTML =
      legend() +
      '<div class="tabs" data-sprint-tabs>' +
      '<div class="tablist" role="tablist" aria-label="Sprints">' + tabs + "</div>" +
      sprints.map(panel).join("") +
      "</div>";
    bindTabs(root.querySelector("[data-sprint-tabs]"));
  }

  function bindTabs(scope) {
    if (!scope) return;
    var tabs = scope.querySelectorAll('[role="tab"]');
    var panels = scope.querySelectorAll('[role="tabpanel"]');
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        var id = tab.getAttribute("aria-controls");
        tabs.forEach(function (other) {
          other.setAttribute("aria-selected", other === tab ? "true" : "false");
        });
        panels.forEach(function (panel) {
          panel.hidden = panel.id !== id;
        });
      });
    });
  }

  function fail(error) {
    root.innerHTML =
      '<p class="note">Sprint metadata could not be loaded from <code>metadata.json</code>. ' +
      esc(error && error.message ? error.message : "Request failed") +
      ".</p>";
  }

  var url = new URL(root.getAttribute("data-metadata") || "metadata.json", document.baseURI);
  fetch(url.href)
    .then(function (response) {
      if (!response.ok) throw new Error("HTTP " + response.status);
      return response.json();
    })
    .then(render)
    .catch(fail);
})();
