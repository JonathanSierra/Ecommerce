<template>
    <div class="Header">
        <div class="headerSections">
            <div class="headerSection1">
                <img src="" alt="Logo">
                <span>Ecommerce</span>
            </div>
            <div class="headerSection2">
                <div class="inputWrapper">
                    <img src="../assets/icon_search.svg" class="search-icon-1" alt="Buscar">
                    <input type="text" class="text-input-4" placeholder="Buscar...">
                </div>
            </div>
            <div class="headerSection3">
                <div class="sectionContainer"><img src="../assets/favorite.svg" alt=""></div>
                <div class="sectionContainer"><img src="../assets/person.svg" alt=""><span>Login</span></div>
                <div class="sectionContainer"><img src="../assets/shopping_cart.svg" alt=""></div>
            </div>
        </div>
        <nav class="categories-container">
            <ul class="categories1">
                <li class="categorie"><a href=""><span>Products</span></a></li>
                <li class="categorie"><a href=""><span>SALE</span></a></li>
                <li class="categorie"><a href=""><span>Inspiration</span></a></li>
                <li class="categorie"><a href=""><span>Brands</span></a></li>
                <li class="categorie"><a href=""><span>Outlet</span></a></li>
            </ul>
            <ul class="categories2">
                <li class="categorie"><a href=""><span>Shipping</span></a></li>
                <li class="categorie"><a href=""><span>Returns and Warranty</span></a></li>
                <li class="categorie"><a href=""><span>Contact</span></a></li>
            </ul>
        </nav>
    </div>
</template>

<script setup>

</script>

<style scoped>
.Header {
    display: flex;
    flex-direction: column;
    width: 100%;
    gap: 0.5rem;
    height: 9rem;
    background-color: #ffffff;
    border-bottom: #EBEBEB solid 2px;
    padding: 0;
}

.Header h1 {
    display: flex;
    flex: 1;
    justify-content: center;
    align-items: center;
    padding: 1rem 0;
    text-align: center;
    font-size: 2rem;
}

.headerSections {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin: 0 1rem 0 1rem;
    height: 4rem;
    flex: 1;
}

.headerSection1,
.headerSection2,
.headerSection3 {
    display: flex;
}

.headerSection1 {
    align-self: center;
    margin: 0 0 0 4rem;
    gap: 1rem;
}

.headerSection1 span {
    font-weight: bold;
    font-size: 1.5rem;
}

.inputWrapper {
    position: relative;
    display: inline-block;
}

.text-input-4 {
    width: 612px;
    height: 42px;
    padding: 0 8px 0 42px;
    /* espacio a la izquierda para el ícono */
    background: #FFFFFF;
    border: 2px solid #C0C0C0;
    border-radius: 21px;
    color: #444444;
    font-family: "Source Sans 3", sans-serif;
    font-weight: 400;
    font-size: 16px;
    text-align: left;
}

.text-input-4::placeholder {
    color: #808080;
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.search-icon-1 {
    position: absolute;
    left: 12px;
    top: 50%;
    transform: translateY(-50%);
    width: 26px;
    height: 26px;
    fill: #444444;
    pointer-events: none;
    /* para que no bloquee clics en el input */
}

.headerSection2 input {
    width: 650px;
    height: 45px;
    padding: 0px 8px 0px 42px;
    background: #FFFFFF;
    border: 2px solid #C0C0C0;
    border-radius: 21px;
    color: #C0C0C0;
    font-family: "Source Sans 3";
    font-weight: 400;
    font-size: 16px;
    text-align: left;
}

.headerSection3 {
    height: 3rem;
    margin: 0 1rem 0 0;
    gap: 1rem;
    justify-content: space-between;
    width: 12rem;
}

.sectionContainer {
    display: flex;
    gap: 5px;
    align-items: center;
}

.sectionContainer img {
    width: 30px;
    height: 30px;
    cursor: pointer;
}

.sectionContainer span {
    font-weight: bold;
}

.categories-container {
    display: flex;
    justify-content: space-around;
    width: 100%;
}

.categories1 {
    display: flex;
    justify-content: center;
    list-style: none;
    padding: 0;
    margin: 0;
    gap: 2rem;
}

.categories2 {
    display: flex;
    justify-content: center;
    list-style: none;
    padding: 0;
    margin: 0 0 0 5rem;
    gap: 2rem;
}

.categorie {
    font-size: 1.05rem;
    cursor: pointer;
    display: flex;
    align-items: center;
    margin: 1rem;
}

.categorie span {
    font-weight: bold;
}

.categorie a {
    text-decoration: none;
    color: inherit;
    transition: color 0.3s ease;
}

.categorie:hover {
    text-decoration: underline;
}
</style>