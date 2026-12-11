# Sales aggregation and trends

Historical source excerpt. Original source: `BACKEND/app/repository/data_repositories/sell_analytics_repository.py`. This sample is presented for code review, not execution. Imports and runtime context may be omitted. Data access examples assume a separately authenticated and authorized user context; they are not endpoint implementations.

```python
filter_user_db_sell = (
    db.query(
        SellProduct.products_id,
        func.sum(SellProduct.quantity_sell).label("total_quantity"),
        func.sum(SellProduct.price_unit * SellProduct.quantity_sell).label("total_revenue"),
        Product.name_product
    )
    .join(Product, Product.products_id == SellProduct.products_id)
    .filter(SellProduct.user_id == user_id)
    .group_by(SellProduct.products_id, Product.name_product)
    .order_by(func.sum(SellProduct.quantity_sell).desc())
    .all()
)

# Convertir los resultados en una lista de diccionarios
sell_analytics = []
for products_id, total_quantity, total_revenue, name_product in filter_user_db_sell:
    sell_analytics.append({
        "products_id": products_id,
        "name_product": name_product,
        "total_quantity": total_quantity,
        "total_revenue": total_revenue
    })

return sell_analytics
```
