// Reading and self-checks work without JavaScript or browser storage.
const russian = document.documentElement.lang === "ru";
const lessons = document.querySelectorAll("main details[data-step]");
const progress = document.createElement("p");
progress.setAttribute("role", "status");
document.getElementById("start").before(progress);
const boxes = [];
function update() {
    const n = boxes.filter(box => box.checked).length;
    progress.textContent = russian
        ? `Пройдено занятий · ${n} из ${boxes.length}`
        : `Sessions completed · ${n} of ${boxes.length}`;
}
lessons.forEach((lesson, i) => {
    const step = lesson.dataset.step || String(i + 1);
    // Keep progress for the original six lessons when adding lab sessions.
    const key = "longevity.biology.v1." + (/^\d+$/.test(step) ? Number(step) - 1 : step);
    const label = document.createElement("label");
    const box = document.createElement("input");
    box.type = "checkbox";
    box.style.cssText = "display:inline-block;width:18px;height:18px;vertical-align:middle;margin:0 8px 0 0;accent-color:#ada4ff";
    label.style.cssText = "cursor:pointer;display:inline-block;font-size:15px;padding:8px 0";
    label.append(box, russian ? `Занятие ${step} пройдено` : `Session ${step} complete`);
    lesson.after(label);
    boxes.push(box);
    try { box.checked = localStorage.getItem(key) === "1"; } catch {}
    box.addEventListener("change", () => {
        try { localStorage.setItem(key, box.checked ? "1" : "0"); } catch {}
        update();
    });
});
update();
