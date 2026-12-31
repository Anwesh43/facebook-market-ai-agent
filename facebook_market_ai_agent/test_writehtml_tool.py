from tools.facebook_tools import writeHTML

htmlStr = """
	
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>ShopNest - Online Shopping</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: #f8fafc;
            color: #1e293b;
        }

        button {
            cursor: pointer;
            font: inherit;
        }

        header {
            background: #ffffff;
            padding: 20px 6%;
            display: flex;
            align-items: center;
            justify-content: space-between;
            gap: 20px;
            position: sticky;
            top: 0;
            z-index: 100;
            box-shadow: 0 2px 15px #00000008;
        }

        .logo {
            font-size: 28px;
            font-weight: bold;
            color: #4f46e5;
        }

        nav {
            display: flex;
            gap: 25px;
        }

        nav a {
            text-decoration: none;
            color: #334155;
            font-weight: 500;
        }

        nav a:hover {
            color: #4f46e5;
        }

        .primary-btn {
            background: #4f46e5;
            color: white;
            border: none;
            padding: 12px 20px;
            border-radius: 8px;
            transition: 0.2s;
        }

        .primary-btn:hover {
            background: #3730a3;
        }

        .hero {
            margin: 30px 6%;
            padding: 80px 50px;
            border-radius: 24px;
            background: linear-gradient(
                120deg, #312e81, #6366f1
            );
            color: white;
        }

        .hero span {
            color: #c7d2fe;
            font-size: 14px;
            letter-spacing: 3px;
        }

        .hero h1 {
            font-size: clamp(36px, 6vw, 64px);
            max-width: 650px;
            margin: 20px 0;
        }

        .hero p {
            font-size: 18px;
            line-height: 1.6;
            color: #e0e7ff;
            margin-bottom: 30px;
        }

        .hero button {
            background: white;
            color: #4338ca;
            border: none;
            border-radius: 8px;
            padding: 15px 30px;
            font-weight: bold;
        }

        .products-section {
            padding: 35px 6% 70px;
        }

        .section-heading {
            margin-bottom: 25px;
        }

        .section-heading h2 {
            font-size: 32px;
            margin-bottom: 8px;
        }

        .section-heading p {
            color: #64748b;
        }

        .filters {
            display: flex;
            justify-content: space-between;
            align-items: center;
            gap: 15px;
            flex-wrap: wrap;
            margin-bottom: 30px;
        }

        .categories {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .category-btn {
            padding: 10px 18px;
            border: 1px solid #e2e8f0;
            border-radius: 30px;
            background: white;
            color: #475569;
        }

        .category-btn.active {
            background: #4f46e5;
            color: white;
            border-color: #4f46e5;
        }

        .search-input {
            padding: 12px 16px;
            border: 1px solid #cbd5e1;
            border-radius: 8px;
            font-size: 15px;
            width: 260px;
            outline: none;
        }

        .search-input:focus {
            border-color: #4f46e5;
        }

        .product-grid {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(240px, 1fr));
            gap: 24px;
        }

        .product-card {
            background: white;
            border: 1px solid #e2e8f0;
            border-radius: 16px;
            overflow: hidden;
            transition: 0.25s;
        }

        .product-card:hover {
            transform: translateY(-5px);
            box-shadow: 0 12px 30px #00000010;
        }

        .product-image {
            width: 100%;
            height: 230px;
            object-fit: cover;
            background: #f1f5f9;
        }

        .product-info {
            padding: 20px;
        }

        .product-category {
            color: #64748b;
            font-size: 12px;
            text-transform: uppercase;
            letter-spacing: 1px;
        }

        .product-info h3 {
            margin: 10px 0;
            font-size: 19px;
        }

        .rating {
            color: #f59e0b;
            margin-bottom: 12px;
            font-size: 14px;
        }

        .price {
            font-size: 23px;
            font-weight: bold;
            margin-bottom: 16px;
        }

        .old-price {
            color: #94a3b8;
            font-size: 14px;
            text-decoration: line-through;
            margin-left: 8px;
        }

        .add-to-cart {
            width: 100%;
        }

        .overlay {
            position: fixed;
            inset: 0;
            background: #00000060;
            z-index: 199;
            display: none;
        }

        .overlay.open {
            display: block;
        }

        .cart-panel {
            position: fixed;
            top: 0;
            right: -450px;
            width: min(420px, 100%);
            height: 100%;
            background: white;
            z-index: 200;
            padding: 25px;
            transition: right 0.3s;
            display: flex;
            flex-direction: column;
        }

        .cart-panel.open {
            right: 0;
        }

        .cart-header {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding-bottom: 20px;
            border-bottom: 1px solid #e2e8f0;
        }

        .close-btn {
            background: none;
            border: none;
            font-size: 28px;
        }

        .cart-items {
            flex: 1;
            overflow-y: auto;
            padding: 20px 0;
        }

        .cart-item {
            display: flex;
            align-items: center;
            gap: 15px;
            padding: 15px 0;
            border-bottom: 1px solid #e2e8f0;
        }

        .cart-item img {
            width: 75px;
            height: 75px;
            object-fit: cover;
            border-radius: 8px;
        }

        .cart-item-details {
            flex: 1;
        }

        .cart-item-details h4 {
            margin-bottom: 6px;
        }

        .quantity-controls {
            display: flex;
            align-items: center;
            gap: 12px;
            margin-top: 10px;
        }

        .quantity-controls button {
            border: 1px solid #cbd5e1;
            background: #f8fafc;
            border-radius: 5px;
            width: 28px;
            height: 28px;
        }

        .remove-btn {
            background: none;
            border: none;
            color: #ef4444;
            font-size: 13px;
        }

        .cart-footer {
            border-top: 1px solid #e2e8f0;
            padding-top: 20px;
        }

        .cart-total {
            display: flex;
            justify-content: space-between;
            font-size: 22px;
            font-weight: bold;
            margin-bottom: 20px;
        }

        .checkout-btn {
            width: 100%;
        }

        .empty-message {
            color: #64748b;
            text-align: center;
            padding: 40px 0;
        }

        .benefits {
            display: grid;
            grid-template-columns:
                repeat(auto-fit, minmax(200px, 1fr));
            gap: 25px;
            padding: 40px 6%;
            background: #eef2ff;
            text-align: center;
        }

        .benefit h3 {
            margin: 10px 0;
        }

        .benefit p {
            color: #64748b;
            font-size: 14px;
        }

        .benefit-icon {
            font-size: 30px;
        }

        footer {
            background: #0f172a;
            color: #94a3b8;
            padding: 50px 6%;
            text-align: center;
        }

        footer h2 {
            color: white;
            margin-bottom: 15px;
        }

        footer p {
            line-height: 1.8;
        }

        .toast {
            position: fixed;
            bottom: 25px;
            left: 50%;
            transform: translateX(-50%);
            background: #0f172a;
            color: white;
            padding: 14px 25px;
            border-radius: 10px;
            z-index: 300;
            display: none;
            text-align: center;
        }

        @media (max-width: 768px) {
            nav {
                display: none;
            }

            .hero {
                padding: 50px 25px;
            }

            .search-input {
                width: 100%;
            }

            .product-grid {
                grid-template-columns:
                    repeat(auto-fit, minmax(160px, 1fr));
                gap: 15px;
            }

            .product-image {
                height: 180px;
            }

            .product-info {
                padding: 14px;
            }
        }
    </style>
</head>

<body>

    <header>
        <div class="logo">ShopNest.</div>

        <nav>
            <a href="#">Home</a>
            <a href="#products">Products</a>
            <a href="#benefits">About</a>
            <a href="#footer">Contact</a>
        </nav>

        <button class="primary-btn" onclick="toggleCart()">
            🛒 Cart (<span id="cart-count">0</span>)
        </button>
    </header>

    <section class="hero">
        <span>THE NEW COLLECTION</span>

        <h1>Discover products you'll love.</h1>

        <p>
            Explore premium electronics, fashion and lifestyle
            essentials at unbeatable prices.
        </p>

        <button onclick="document.getElementById('products').scrollIntoView({behavior: 'smooth'})">
            Shop Now →
        </button>
    </section>

    <section class="products-section" id="products">

        <div class="section-heading">
            <h2>Featured Products</h2>
            <p>Handpicked products for your everyday lifestyle.</p>
        </div>

        <div class="filters">

            <div class="categories">
                <button class="category-btn active"
                    onclick="filterCategory('All', this)">
                    All
                </button>

                <button class="category-btn"
                    onclick="filterCategory('Electronics', this)">
                    Electronics
                </button>

                <button class="category-btn"
                    onclick="filterCategory('Fashion', this)">
                    Fashion
                </button>

                <button class="category-btn"
                    onclick="filterCategory('Accessories', this)">
                    Accessories
                </button>
            </div>

            <input
                type="search"
                id="search"
                class="search-input"
                placeholder="Search products..."
                oninput="renderProducts()"
            >

        </div>

        <div class="product-grid" id="product-grid"></div>

    </section>

    <section class="benefits" id="benefits">

        <div class="benefit">
            <div class="benefit-icon">🚚</div>
            <h3>Free Shipping</h3>
            <p>On orders above $100</p>
        </div>

        <div class="benefit">
            <div class="benefit-icon">🔒</div>
            <h3>Secure Payments</h3>
            <p>Safe and encrypted transactions</p>
        </div>

        <div class="benefit">
            <div class="benefit-icon">📦</div>
            <h3>Easy Returns</h3>
            <p>30-day return policy</p>
        </div>

        <div class="benefit">
            <div class="benefit-icon">🎧</div>
            <h3>24/7 Support</h3>
            <p>We're always here to help</p>
        </div>

    </section>

    <footer id="footer">
        <h2>ShopNest.</h2>
        <p>Your destination for premium everyday products.</p>
        <p>Email: support@example.com</p>
        <p>© 2026 ShopNest. All rights reserved.</p>
    </footer>

    <div class="overlay" id="overlay" onclick="toggleCart()"></div>

    <aside class="cart-panel" id="cart-panel">

        <div class="cart-header">
            <h2>Shopping Cart</h2>

            <button class="close-btn" onclick="toggleCart()">
                &times;
            </button>
        </div>

        <div class="cart-items" id="cart-items"></div>

        <div class="cart-footer">

            <div class="cart-total">
                <span>Total</span>
                <span id="cart-total">$0.00</span>
            </div>

            <button class="primary-btn checkout-btn"
                onclick="checkout()">
                Proceed to Checkout
            </button>

        </div>

    </aside>

    <div class="toast" id="toast"></div>

    <script>
        const products = [
            {
                id: 1,
                name: "Wireless Headphones",
                category: "Electronics",
                price: 89.99,
                oldPrice: 129.99,
                rating: 4.8,
                image: "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=600"
            },
            {
                id: 2,
                name: "Premium Smartwatch",
                category: "Electronics",
                price: 149.99,
                oldPrice: 199.99,
                rating: 4.7,
                image: "https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=600"
            },
            {
                id: 3,
                name: "Classic Sneakers",
                category: "Fashion",
                price: 79.99,
                oldPrice: 99.99,
                rating: 4.6,
                image: "https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=600"
            },
            {
                id: 4,
                name: "Travel Backpack",
                category: "Accessories",
                price: 59.99,
                oldPrice: 89.99,
                rating: 4.5,
                image: "https://images.unsplash.com/photo-1553062407-98eeb64c6a62?w=600"
            },
            {
                id: 5,
                name: "Digital Camera",
                category: "Electronics",
                price: 399.99,
                oldPrice: 499.99,
                rating: 4.9,
                image: "https://images.unsplash.com/photo-1516035069371-29a1b244cc32?w=600"
            },
            {
                id: 6,
                name: "Designer Sunglasses",
                category: "Accessories",
                price: 49.99,
                oldPrice: 69.99,
                rating: 4.4,
                image: "https://images.unsplash.com/photo-1511499767150-a48a237f0083?w=600"
            },
            {
                id: 7,
                name: "Cotton T-Shirt",
                category: "Fashion",
                price: 24.99,
                oldPrice: 39.99,
                rating: 4.5,
                image: "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?w=600"
            },
            {
                id: 8,
                name: "Mechanical Keyboard",
                category: "Electronics",
                price: 119.99,
                oldPrice: 159.99,
                rating: 4.8,
                image: "https://images.unsplash.com/photo-1587829741301-dc798b83add3?w=600"
            }
        ];

        let cart = [];

        try {
            cart = JSON.parse(localStorage.getItem("shopnest-cart")) || [];
        } catch {
            cart = [];
        }

        let selectedCategory = "All";
        let toastTimer;

        function formatPrice(price) {
            return "$" + price.toFixed(2);
        }

        function renderProducts() {

            const search = document
                .getElementById("search")
                .value.toLowerCase();

            const filtered = products.filter(product => {

                const matchesCategory =
                    selectedCategory === "All" ||
                    product.category === selectedCategory;

                const matchesSearch =
                    product.name.toLowerCase().includes(search);

                return matchesCategory && matchesSearch;
            });

            const grid = document.getElementById("product-grid");

            if (!filtered.length) {
                grid.innerHTML =
                    '<p class="empty-message">No products found.</p>';
                return;
            }

            grid.innerHTML = filtered.map(product => `
                <article class="product-card">

                    <img
                        class="product-image"
                        src="${product.image}"
                        alt="${product.name}"
                        loading="lazy"
                    >

                    <div class="product-info">

                        <span class="product-category">
                            ${product.category}
                        </span>

                        <h3>${product.name}</h3>

                        <div class="rating">
                            ★★★★★ (${product.rating})
                        </div>

                        <div class="price">
                            ${formatPrice(product.price)}

                            <span class="old-price">
                                ${formatPrice(product.oldPrice)}
                            </span>
                        </div>

                        <button
                            class="primary-btn add-to-cart"
                            onclick="addToCart(${product.id})"
                        >
                            Add to Cart
                        </button>

                    </div>

                </article>
            `).join("");
        }

        function filterCategory(category, button) {

            selectedCategory = category;

            document.querySelectorAll(".category-btn")
                .forEach(btn => btn.classList.remove("active"));

            button.classList.add("active");

            renderProducts();
        }

        function addToCart(productId) {

            const existing = cart.find(
                item => item.id === productId
            );

            if (existing) {
                existing.quantity++;
            } else {
                cart.push({
                    id: productId,
                    quantity: 1
                });
            }

            updateCart();
            showToast("Product added to cart!");
        }

        function changeQuantity(productId, amount) {

            const item = cart.find(
                item => item.id === productId
            );

            if (!item) return;

            item.quantity += amount;

            if (item.quantity <= 0) {
                cart = cart.filter(
                    item => item.id !== productId
                );
            }

            updateCart();
        }

        function removeFromCart(productId) {

            cart = cart.filter(
                item => item.id !== productId
            );

            updateCart();
            showToast("Product removed from cart.");
        }

        function updateCart() {

            const cartItems = document.getElementById("cart-items");

            let total = 0;
            let count = 0;

            cart = cart.filter(item =>
                products.some(product => product.id === item.id)
            );

            if (!cart.length) {
                cartItems.innerHTML = `
                    <p class="empty-message">
                        Your shopping cart is empty.
                    </p>
                `;
            } else {

                cartItems.innerHTML = cart.map(item => {

                    const product = products.find(
                        product => product.id === item.id
                    );

                    total += product.price * item.quantity;
                    count += item.quantity;

                    return `
                        <div class="cart-item">

                            <img
                                src="${product.image}"
                                alt="${product.name}"
                            >

                            <div class="cart-item-details">

                                <h4>${product.name}</h4>

                                <p>
                                    ${formatPrice(product.price)}
                                </p>

                                <div class="quantity-controls">

                                    <button onclick="changeQuantity(${item.id}, -1)">
                                        −
                                    </button>

                                    <span>${item.quantity}</span>

                                    <button onclick="changeQuantity(${item.id}, 1)">
                                        +
                                    </button>

                                </div>

                            </div>

                            <button class="remove-btn"
                                onclick="removeFromCart(${item.id})">
                                Remove
                            </button>

                        </div>
                    `;
                }).join("");
            }

            document.getElementById("cart-count").textContent = count;

            document.getElementById("cart-total").textContent =
                formatPrice(total);

            localStorage.setItem(
                "shopnest-cart",
                JSON.stringify(cart)
            );
        }

        function toggleCart() {

            document.getElementById("cart-panel")
                .classList.toggle("open");

            document.getElementById("overlay")
                .classList.toggle("open");
        }

        function showToast(message) {

            const toast = document.getElementById("toast");

            toast.textContent = message;
            toast.style.display = "block";

            clearTimeout(toastTimer);

            toastTimer = setTimeout(() => {
                toast.style.display = "none";
            }, 2500);
        }

        function checkout() {

            if (!cart.length) {
                showToast("Your cart is empty!");
                return;
            }

            alert(
                "This is a demo checkout. " +
                "No payment has been processed."
            );
        }

        renderProducts();
        updateCart();

    </script>

</body>
</html>

"""

if __name__ == "__main__":
	writeHTML(htmlStr, "test_Ecom.html")
