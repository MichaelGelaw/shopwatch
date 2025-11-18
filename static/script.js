// Live search
const searchBar = document.getElementById("searchBar");
const categoryFilter = document.getElementById("categoryFilter");
const cards = document.querySelectorAll(".card");

// Set the star fill for each rating element using its containing card's data-rating
cards.forEach(card => {
    const ratingValue = parseFloat(card.dataset.rating || '0');
    const ratingEl = card.querySelector('.rating');
    if (ratingEl) {
        ratingEl.style.setProperty('--rating', ratingValue);
    }
});

const filterCards = () => {
    const term = (searchBar.value || "").toLowerCase();
    const selectedCategory = categoryFilter.value;

    cards.forEach(c => {
        const name = (c.dataset.name || "").toLowerCase();
        const matchesSearch = name.includes(term);
        const matchesCategory = selectedCategory === "" || c.dataset.category === selectedCategory;

        c.style.display = matchesSearch && matchesCategory ? "flex" : "none";
    });
};

searchBar.addEventListener("input", filterCards);
categoryFilter.addEventListener("change", filterCards);

// Toggle title "More/Less"
document.querySelectorAll(".more-btn").forEach(btn => {
    btn.addEventListener("click", (e) => {
        const card = btn.closest(".card");
        const shortEl = card.querySelector(".desc-short");
        const fullEl = card.querySelector(".desc-full");
        if (!fullEl || !shortEl) return;

        if (fullEl.style.display === "none") {
            fullEl.style.display = "inline";
            shortEl.style.display = "none";
            btn.textContent = "Less";
        } else {
            fullEl.style.display = "none";
            shortEl.style.display = "inline";
            btn.textContent = "More";
        }
    });
});

document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll(".watch-btn").forEach(btn => {
        btn.addEventListener("click", async () => {
            const productId = btn.getAttribute("data-product-id");
            const isAdded = btn.getAttribute("data-added") === "true";

            // Toggle button UI
            btn.setAttribute("data-added", !isAdded);
            btn.textContent = isAdded ? "Add to Watchlist" : "Added";

            // Toast notification
            Toastify({
                text: isAdded ? "Removed from watchlist" : "Added to watchlist",
                duration: 2000,
                gravity: "bottom",
                position: "right",
                backgroundColor: isAdded ? "#d97706" : "#4caf50"
            }).showToast();

            // Send POST request to Flask
            try {
                await fetch("/update_watchlist", {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json"
                    },
                    body: JSON.stringify({ product_id: productId })
                });
            } catch (err) {
                console.error("Failed to update watchlist:", err);
            }
        });
    });
});
