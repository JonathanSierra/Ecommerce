<template>
    <div class="main-container">
        <span>Estos son nuestros productos:</span>
        <div class="products">
            <div class="product">Producto</div>
            <div class="product">Producto</div>
            <div class="product">Producto</div>
            <div class="product">Producto</div>
            <div class="product">Producto</div>
        </div>
    </div>
</template>

<script setup>

</script>

<style scoped>
.main-container {
    padding: 2rem;
    display: flex;
    flex-direction: column;
    gap: 2rem;
}

.main-container span {
    font-size: 1.5rem;
    font-weight: bold;
}

.products {
    display: flex;
    flex-wrap: wrap;
    gap: 2rem;
    justify-content: center;
    align-items: flex-start;
}

.product {
    flex: 0 1 300px;
    min-height: 200px;
    border: 1px solid #ccc;
    padding: 1rem;
    border-radius: 8px;
    display: flex;
    justify-content: center;
    align-items: center;
    background-color: #f5f5f5;
    transition: transform 0.2s ease;
}

.product:hover {
    transform: translateY(-5px);
    box-shadow: 0 4px 8px rgba(0,0,0,0.1);
    justify-content: center;
    align-items: center;
}
.product{
    display: flex;
    border: 2px solid blue;
    width: 10rem;
    height: 18rem;
    justify-content: center;
    align-items: center;
}
</style>