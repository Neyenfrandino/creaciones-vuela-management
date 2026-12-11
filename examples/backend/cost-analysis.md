# Cost and margin analysis

Historical source excerpt. Original source: `BACKEND/app/repository/data_repositories/cost_analytics_repository.py`. This sample is presented for code review, not execution. Imports and runtime context may be omitted. Data access examples assume a separately authenticated and authorized user context; they are not endpoint implementations.

```python
filter_user_db_product = (
    db.query(
        Product,  # Incluimos el modelo en el query
        (Product.price_sell_client_final - Product.price_production).label("profit_margin")  # Cálculo de la ganancia
    )
    .filter(Product.user_id == user_id).all()
)

# Convertir los resultados en una lista de diccionarios
profit_analytics = []
for product, profit_margin in filter_user_db_product:
    profit_analytics.append({
        "products_id": product.products_id,
        "name_product": product.name_product,
        "price_sell_client_final": product.price_sell_client_final,
        "price_production": product.price_production,
        "profit_margin": profit_margin
    })
   
return profit_analytics
```
