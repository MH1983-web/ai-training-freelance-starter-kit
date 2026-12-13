"use strict";
// Offline practice. No accounts, network requests, telemetry or automatic storage.
const dataset = JSON.parse(document.getElementById("exercise-data").textContent);
let index = 0;
const attempts = [];
const byId = (id) => document.getElementById(id);
const text = (id, value) => { byId(id).textContent = value; };

function render() {
  const task = dataset.tasks[index];
  text("task-count", `Exercise ${index + 1} of ${dataset.tasks.length}`);
  text("task-skill", task.skill);
  text("task-title", task.title);
  text("task-rules", task.instructions);
  text("task-prompt", task.prompt);
  const options = byId("options");
  options.replaceChildren();
  for (const choice of task.options) {
    const label = document.createElement("label");
    const radio = document.createElement("input");
    radio.type = "radio";
    radio.name = "decision";
    radio.value = choice;
    label.append(radio, document.createTextNode(" " + choice));
    options.append(label);
  }
  byId("reason").value = "";
  byId("feedback").hidden = true;
  byId("reviewed").checked = false;
  byId("self-review").hidden = true;
  byId("next").disabled = true;
  byId("submit").disabled = false;
  text("status", "Choose a label and explain the evidence before checking feedback.");
}

byId("exercise-form").addEventListener("submit", (event) => {
  event.preventDefault();
  // Do not duplicate a recorded task if the form is submitted again by a
  // keyboard or accessibility interaction after feedback is already visible.
  if (attempts.some((attempt) => attempt.task_id === dataset.tasks[index].id)) return;
  const choice = document.querySelector('input[name="decision"]:checked');
  const rationale = byId("reason").value.trim();
  if (!choice || rationale.length < 30) {
    text("status", "Choose one answer and write at least 30 characters explaining the rule and evidence.");
    return;
  }
  const task = dataset.tasks[index];
  const match = choice.value === task.answer;
  attempts.push({task_id: task.id, skill: task.skill, choice: choice.value, rationale,
    reference_label: task.answer, label_match: match, self_reviewed: false});
  text("feedback-label", match ? "Your label matches the practice reference." : "Your label differs from the practice reference.");
  text("feedback-answer", `Reference label: ${task.answer}`);
  text("feedback-reason", task.rationale);
  text("review-prompt", task.review_prompt);
  byId("feedback").hidden = false;
  byId("self-review").hidden = false;
  byId("submit").disabled = true;
  for (const radio of document.querySelectorAll('input[name="decision"]')) radio.disabled = true;
  byId("reason").readOnly = true;
  text("status", "Read the feedback, compare your reasoning, then tick the self-review box to continue.");
  updateProgress();
});

byId("reviewed").addEventListener("change", () => {
  if (!attempts.length) return;
  attempts[attempts.length - 1].self_reviewed = byId("reviewed").checked;
  byId("next").disabled = !byId("reviewed").checked;
  updateProgress();
});

function updateProgress() {
  const matched = attempts.filter((a) => a.label_match).length;
  const reviewed = attempts.filter((a) => a.self_reviewed).length;
  text("progress", `${attempts.length}/${dataset.tasks.length} attempted · ${matched} label matches · ${reviewed} self-reviewed`);
}

byId("next").addEventListener("click", () => {
  const current = attempts.find((attempt) => attempt.task_id === dataset.tasks[index].id);
  if (!current?.self_reviewed) return;
  if (index + 1 < dataset.tasks.length) {
    index += 1;
    byId("reason").readOnly = false;
    render();
    byId("task-title").focus();
  } else {
    byId("exercise-form").hidden = true;
    byId("completion").hidden = false;
    text("status", "Practice set completed. Export your work and review your rationales with the rubric.");
  }
});

byId("export").addEventListener("click", () => {
  const content = {schema: "ai-training-practice-submission-v1", practice_only: true,
    task_set: dataset.schema, attempted_tasks: attempts.length,
    completed_tasks: attempts.filter((attempt) => attempt.self_reviewed).length,
    total_tasks: dataset.tasks.length,
    boundary: "Label matches are not an assessment of rationale quality, employability, or client readiness.", attempts};
  const blob = new Blob([JSON.stringify(content, null, 2)], {type: "application/json"});
  const url = URL.createObjectURL(blob);
  const link = document.createElement("a");
  link.href = url;
  link.download = "my-ai-training-practice.json";
  link.click();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
});

render();
