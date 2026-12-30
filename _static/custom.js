/* The theme connects the sidebar buttons to hidden copies in the page header,
   so the visible buttons do nothing. Pass their clicks on to those copies. */
document.addEventListener("DOMContentLoaded", () => {
    for (const name of [".primary-toggle", ".secondary-toggle"]) {
        const connected = document.querySelector(name);
        document.querySelectorAll(name).forEach((button) => {
            if (button !== connected) {
                button.addEventListener("click", () => connected.click());
            }
        });
    }
});
