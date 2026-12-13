"use strict";
// Behavioral tests with a small DOM adapter. This is not a visual browser test.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const path = require("node:path");
const data = JSON.parse(fs.readFileSync(path.join(__dirname, "exercises.json"), "utf8"));

function element() {
  return {textContent: "", value: "", checked: false, disabled: false, hidden: false,
    readOnly: false, children: [], listeners: {},
    append(...children) { this.children.push(...children); },
    replaceChildren() { this.children = []; },
    addEventListener(name, handler) { this.listeners[name] = handler; },
    focus() {}, click() { this.clicked = true; }};
}
const nodes = new Map();
function get(id) { if (!nodes.has(id)) nodes.set(id, element()); return nodes.get(id); }
get("exercise-data").textContent = JSON.stringify(data);
let radioNodes = [];
let exported;
const document = {
  getElementById: get,
  createElement(tag) { const e = element(); if (tag === "input") radioNodes.push(e); return e; },
  createTextNode(value) { return {textContent: value}; },
  querySelector() { return radioNodes.find(r => r.checked); },
  querySelectorAll() { return radioNodes; }
};
get("options").replaceChildren = function() { this.children = []; radioNodes = []; };
const context = {document, Blob: class {constructor(parts) {exported = parts.join("");}},
  URL: {createObjectURL() {return "blob:test";}, revokeObjectURL() {}}, setTimeout() {}};
vm.runInNewContext(fs.readFileSync(path.join(__dirname, "practice.js"), "utf8"), context);
const submit = () => get("exercise-form").listeners.submit({preventDefault() {}});

assert.match(get("task-count").textContent, /1 of 12/);
submit();
assert.match(get("status").textContent, /Choose one answer/);
assert.equal(get("submit").disabled, false);
get("next").listeners.click();
assert.match(get("task-count").textContent, /1 of 12/);

for (let i = 0; i < data.tasks.length; i++) {
  const task = data.tasks[i];
  // Intentionally get the first label wrong, then answer the rest correctly.
  const selected = i === 0 ? task.options.find(x => x !== task.answer) : task.answer;
  radioNodes.find(r => r.value === selected).checked = true;
  get("reason").value = "My reasoning cites the explicit rule and the supplied evidence.";
  submit();
  assert.equal(get("feedback").hidden, false);
  assert.equal(get("submit").disabled, true);
  assert.equal(get("reason").readOnly, true);
  assert.equal(get("next").disabled, true);
  assert.equal(get("feedback-answer").textContent, "Reference label: " + task.answer);
  // Repeated submit must not duplicate a task; export must distinguish an
  // attempted task from one whose mandatory self-review is complete.
  submit();
  get("export").listeners.click();
  const partial = JSON.parse(exported);
  assert.equal(partial.attempted_tasks, i + 1);
  assert.equal(partial.completed_tasks, i);
  assert.equal(partial.attempts.length, i + 1);
  get("next").listeners.click();
  assert.equal(get("task-count").textContent, `Exercise ${i + 1} of 12`);
  get("reviewed").checked = true;
  get("reviewed").listeners.change();
  assert.equal(get("next").disabled, false);
  get("next").listeners.click();
}
assert.equal(get("completion").hidden, false);
assert.equal(get("exercise-form").hidden, true);
get("export").listeners.click();
const submission = JSON.parse(exported);
assert.equal(submission.completed_tasks, 12);
assert.equal(submission.attempted_tasks, 12);
assert.equal(submission.attempts.filter(a => a.label_match).length, 11);
assert.equal(submission.attempts.filter(a => a.self_reviewed).length, 12);
assert.equal(submission.practice_only, true);
assert.match(submission.boundary, /not an assessment of rationale quality/);
console.log("Practice behavior passed: input validation, feedback, review gating, all 12 tasks, and export.");
