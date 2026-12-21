(() => {
    const normalize = value =>
        (value || "").normalize("NFKC").toLocaleLowerCase();

    const collator = new Intl.Collator(undefined, {
        numeric: true,
        sensitivity: "base"
    });

    document.querySelectorAll("[data-collection]").forEach(collection => {
        const controls = collection.querySelector(".collection-controls");
        const search = collection.querySelector("[data-collection-search]");
        const sort = collection.querySelector("[data-collection-sort]");
        const grid = collection.querySelector(".collection-grid");
        const empty = collection.querySelector("[data-collection-empty]");

        const items = Array.from(grid.children).map((element, index) => ({
            element,
            index,
            title: element.dataset.title || "",
            creator: element.dataset.creator || "",
            year: Number(element.dataset.year) || 0,
            note: element.dataset.note || ""
        }));

        if (items.length < 2) return;

        function update() {
            const query = normalize(search.value).trim();
            const sorted = [...items];

            switch (sort.value) {
                case "creator":
                    sorted.sort((a, b) =>
                        collator.compare(a.creator, b.creator) ||
                        (a.year || 9999) - (b.year || 9999) ||
                        collator.compare(a.title, b.title)
                    );
                    break;

                case "title":
                    sorted.sort((a, b) =>
                        collator.compare(a.title, b.title)
                    );
                    break;

                case "newest":
                    sorted.sort((a, b) => b.year - a.year);
                    break;

                case "oldest":
                    sorted.sort((a, b) =>
                        (a.year || 9999) - (b.year || 9999)
                    );
                    break;

                default:
                    sorted.sort((a, b) => a.index - b.index);
            }

            let visible = 0;

            for (const item of sorted) {
                const text = normalize([
                    item.title,
                    item.creator,
                    item.year,
                    item.note
                ].join(" "));

                const matches = query.split(/\s+/).every(
                    word => text.includes(word)
                );

                item.element.hidden = !matches;

                if (matches) visible++;

                grid.appendChild(item.element);
            }

            empty.hidden = visible !== 0;
        }

        search.addEventListener("input", update);
        sort.addEventListener("change", update);

        controls.hidden = false;
    });
})();
