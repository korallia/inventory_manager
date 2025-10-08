from db import SessionLocal
from Services.product_service import *
from Services.category_service import *
from Services.unit_service import *

def test_services():
    db = SessionLocal()

    # -------- UNIT TEST --------
    print("\n=== UNIT TEST ===")
    unit = add_unit(db, {"name": "Litre"})
    print("Ajouté:", unit.name)

    unit = update_unit(db, unit.id, {"name": "Millilitre"})
    print("Modifié:", unit.name)

    unit_fetched = get_unit_by_id(db, unit.id)
    print("Par ID:", unit_fetched.name)

    all_units = list_units(db)
    print("Liste:", [u.name for u in all_units])

    deleted = delete_unit(db, unit.id)
    print("Supprimé:", deleted)

    # -------- CATEGORY TEST --------
    print("\n=== CATEGORY TEST ===")
    category = add_category(db, {"name": "Résine"})
    print("Ajouté:", category.name)

    category = update_category(db, category.id, {"name": "Résine Époxy"})
    print("Modifié:", category.name)

    category_fetched = get_category_by_id(db, category.id)
    print("Par ID:", category_fetched.name)

    all_categories = list_categories(db)
    print("Liste:", [c.name for c in all_categories])

    deleted = delete_category(db, category.id)
    print("Supprimé:", deleted)

    # -------- PRODUCT TEST --------
    print("\n=== PRODUCT TEST ===")

    # Il faut d'abord recréer les dépendances unit et category
    unit = add_unit(db, {"name": "Litre"})
    category = add_category(db, {"name": "Résine"})

    product = add_product(db, {
        "name": "Résine A",
        "category_id": category.id,
        "unit_id": unit.id,
        "available_quantity": 10.5,
        "individual_cost": 22.5
    })
    print("Ajouté:", product.name)

    product = update_product(db, product.id, {
        "available_quantity": 20.0,
        "individual_cost": 25.0
    })
    print("Modifié:", product.available_quantity, product.individual_cost)

    product_fetched = get_product_by_id(db, product.id)
    print("Par ID:", product_fetched.name)

    all_products = list_products(db)
    print("Liste:", [p.name for p in all_products])

    deleted = delete_product(db, product.id)
    print("Supprimé:", deleted)

    # Cleanup
    delete_unit(db, unit.id)
    delete_category(db, category.id)

    db.close()



