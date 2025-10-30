<template>
    <div class="main-container">
        <section>
            <div class="presentationContainer">
                <h1>Este es mi Ecommerce</h1>
                <span>Mi nombre es Jonathan Sierra y este es mi Ecommerce</span>
                <div class="buttonGroup">
                    <button id="button1">SHOP SALES</button>
                    <button id="button2">ALL PRODUCTS</button>
                </div>
                <div class="selector">
                    <img src="" alt="">
                    <img src="" alt="">
                    <img src="" alt="">
                </div>
            </div>
        </section>
        <section>
            <div class="categoriesContainer">
                <div class="categorieBox">
                    <span>Bestsellers</span>
                    <img src="" alt="">
                </div>
                <div class="categorieBox">
                    <span>Seasonal</span>
                    <img src="" alt="">
                </div>
                <div class="categorieBox">
                    <span>Category</span>
                    <img src="" alt="">
                </div>
                <div class="categorieBox">
                    <span>Outlet</span>
                    <img src="" alt="">
                </div>
            </div>
        </section>
        <section>
            <div class="sellingMainContainer">
                <div class="labelsContainer">
                    <h1>New Products!</h1>
                    <span>BROWSE ALL PRODUCTS</span>
                </div>
                <div class="productsContainer">
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                </div>
                <div class="promoBox">
                    <h2>Promo Box</h2>
                    <div class="PromoBoxContent">
                        <p>UP TO</p>
                        <p id="percentaje">50%</p>
                        <p>discount on products from Category</p>
                    </div>
                    <span>SHOP NOW</span>
                </div>
                <div class="labelsContainer">
                    <h1>Category Highlights</h1>
                    <span>BROWSE ALL PRODUCTS</span>
                </div>
                <div class="productsContainer">
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                    <div class="product">Producto</div>
                </div>
                <div class="promoBoxesContainer">

                    <div class="promoBox">
                        <h2>Category</h2>
                        <div class="PromoBoxContent">
                            <p>UP TO</p>
                            <p id="percentaje">25%</p>
                            <p>discount on products from Category</p>
                        </div>
                        <span>SHOP NOW</span>
                    </div>
                    <div class="promoBox">
                        <h2>Outlet</h2>
                        <div class="PromoBoxContent">
                            <p>UP TO</p>
                            <p id="percentaje">50%</p>
                            <p>discount on all products</p>
                        </div>
                        <span>SHOP NOW</span>
                    </div>
                </div>
            </div>
        </section>
    </div>
</template>

<script setup>

</script>

<style scoped>
.main-container {
    display: flex;
    flex-direction: column;
    height: 100dvh;
}

.main-container span {
    font-size: 1.5rem;
    font-weight: bold;
}

section {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    width: 100%;
    border-bottom: 2px solid #EBEBEB;
    padding: 3rem 0 3rem 0;
}

.presentationContainer {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 0.75rem;
}

.presentationContainer span {
    font-size: 1.1rem;
    font-weight: normal;
    color: #838383;
}

.categoriesContainer {
    display: flex;
    width: 80%;
    justify-content: space-between;
    align-items: center;
    gap: 2.5rem;
}

.categorieBox {
    display: flex;
    justify-content: center;
    cursor: pointer;
    align-items: center;
    width: 19rem;
    height: 12rem;
    border-radius: 8px;
    background-color: #f0f0f0;
}

.categorieBox span {
    font-size: 1.1rem;
}

.presentationContainer h1 {
    font-size: 2.2rem;
    font-weight: bold;
    color: #313131;
}

.buttonGroup {
    display: flex;
    gap: 1rem;
}

.buttonGroup button {
    padding: 0.75rem 1.5rem;
    font-size: 1rem;
    border: none;
    border-radius: 5px;
    color: white;
    cursor: pointer;
    width: 11rem;
    padding: 1rem;
    margin-top: 2rem;
    font-weight: bold;
    transition: background-color 0.3s ease;
}

.buttonGroup button:hover {
    background-color: #0056b3;
}

#button1 {
    background-color: #313131;
}


#button2 {
    background-color: #fff;
    border: 2px solid #313131;
    color: #313131;
}

.selector {
    display: flex;
    margin-top: 5rem;
    gap: 0.9rem;
    border: 2px solid blue;
}

.selector img {
    width: 0.75rem;
    height: 0.75rem;
    border: 2px solid red;
    cursor: pointer;
}

.sellingMainContainer {
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    width: 80%;
    gap: 3rem;
}

.labelsContainer {
    display: flex;
    flex-direction: row;
    width: 100%;
    justify-content: space-between;
    align-items: center;
}

.labelsContainer h1 {
    font-size: 1.5rem;
    font-weight: bold;
}

.labelsContainer span {
    font-size: 0.8rem;
    text-decoration: underline;
    cursor: pointer;
}

.productsContainer {
    display: flex;
    width: 100%;
    flex-wrap: nowrap;
    gap: 3rem;
    justify-content: space-between;
    align-items: flex-start;
    border: 2px solid red;
}

.product {
    flex: 0 1 300px;
    min-height: 200px;
    padding: 1rem;
    border-radius: 8px;
    justify-content: center;
    align-items: center;
    background-color: #f5f5f5;
    display: flex;
    cursor: pointer;
    border: 2px solid blue;
    height: 22rem;
}

.product:hover {
    transform: translateY(-5px);
    box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
    justify-content: center;
    align-items: center;
}

.promoBoxesContainer {
    display: flex;
    width: 100%;
    gap: 2rem;
    justify-content: space-between;
}

.promoBox {
    display: flex;
    flex-direction: column;
    padding: 3rem;
    background-color: #f0f0f0;
    border-radius: 8px;
    width: 100%;
    height: 20rem;
    justify-content: center;
    align-items: center;
}

.promoBox h2 {
    font-size: 2.5rem;
    font-weight: bold;
    align-self: flex-start;
    margin-bottom: 0.5rem;
    margin: 0;
}

.PromoBoxContent {
    display: flex;
    flex: 1;
    border: 2px solid red;
    align-self: flex-start;
    flex-direction: column;
    margin-bottom: 1rem;
}

.promoBox p {
    font-size: 1.1rem;
    font-weight: bold;
    color: #797979;
}

.promoBox span {
    font-size: 0.8rem;
    text-decoration: underline;
    cursor: pointer;
}

#percentaje {
    flex: 1;
    font-size: 4rem;
    font-weight: bold;
    color: #313131;
}
</style>