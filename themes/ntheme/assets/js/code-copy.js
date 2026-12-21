"use strict";

if (navigator.clipboard?.writeText) {
    document.querySelectorAll(".code-copy").forEach(button => {
        button.hidden = false;

        let timer;

        button.addEventListener("click", async () => {
            clearTimeout(timer);

            try {
                await navigator.clipboard.writeText(button.dataset.code);
                button.textContent = "Copied!";
                button.classList.add("copied");
            } catch {
                button.textContent = "Failed";
            }

            timer = setTimeout(() => {
                button.textContent = "Copy";
                button.classList.remove("copied");
            }, 1800);
        });
    });
}
