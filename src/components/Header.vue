<template>
    <div class="Header">
        <h1><span>Header</span></h1>
        <nav class="categories-container">
            <ul class="categories">
                <li class="categorie"><a href=""><span>Productos1</span></a></li>
                <li class="categorie"><a href=""><span>Productos2</span></a></li>
                <li class="categorie"><a href=""><span>Productos3</span></a></li>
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
    height: 12.5dvh;
    background-color: #ebbe2c;
}

.Header h1 {
    margin: 0;
    padding: 1rem 0;
    text-align: center;
    font-size: 2rem;
}

.categories-container {
    width: 100%;
    background-color: #a88921;
}

.categories {
    display: flex;
    justify-content: center;
    list-style: none;
    padding: 0;
    margin: 0;
    gap: 2rem;
}

.categorie {
    font-size: 1.2rem;
    cursor: pointer;
    display: flex;
    align-items: center;
}

.categorie a {
    text-decoration: none;
    color: inherit;
    transition: color 0.3s ease;
}

.categorie a:hover {
    color: #ffffff;
}
</style>