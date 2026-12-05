from Backend.db import get_connection


def register_user(name, email, password):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        cursor.execute("""
            INSERT INTO `user` (name, email, password)
            VALUES (%s, %s, %s)
        """, (name, email, password))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def verify_user(email, password):

    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        cursor.execute("""
            SELECT id, name, email
            FROM `user`
            WHERE email = %s AND password = %s
        """, (email, password))

        result = cursor.fetchone()

        if result:
            return {
                "id": result["id"],
                "name": result["name"],
                "email": result["email"]
            }

        return None

    finally:
        cursor.close()
        conn.close()


def get_supplier(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        cursor.execute("""
            SELECT * FROM supplier
            WHERE user_id = %s
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def get_customer(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        cursor.execute("""
            SELECT * FROM customer
            WHERE user_id = %s
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()




def get_product(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True)

    try:
        cursor.execute("""
            SELECT
                product.id,
                product.product_name,
                product.price,
                product.qty,
                product.selling_price,
                product.buying_price,
                categories.categories_name
            FROM product
            LEFT JOIN categories
                ON product.categories_id = categories.id
                AND categories.user_id = product.user_id
            WHERE product.user_id = %s  AND product.is_active = TRUE;
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()


def delete_product(product_id, user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        cursor.execute("""
        UPDATE product
        SET is_active = FALSE
        WHERE id = %s AND user_id = %s
    """, (product_id, user_id))


        conn.commit()
        return cursor.rowcount > 0

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def get_categories(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True)

    try:
        cursor.execute("""
            SELECT * FROM categories
            WHERE user_id = %s
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()




def purchase_item(user_id, name, email, address, phone_no,
                  categories_name, product_name, price,
                  purchase_date, qty, unit_cost):

    sub_total = qty * unit_cost

    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        # 1. Find supplier for this user
        cursor.execute("""
            SELECT id FROM supplier
            WHERE name = %s AND user_id = %s
        """, (name, user_id))

        supplier_data = cursor.fetchone()

        if supplier_data:
            supplier_id = supplier_data["id"]

        else:
            cursor.execute("""
                INSERT INTO supplier
                (name, email, address, phone_no, user_id)
                VALUES (%s, %s, %s, %s, %s)
            """, (name, email, address, phone_no, user_id))

            supplier_id = cursor.lastrowid

        # 2. Find category for this user
        cursor.execute("""
            SELECT id FROM categories
            WHERE categories_name = %s AND user_id = %s
        """, (categories_name, user_id))

        categories_data = cursor.fetchone()

        if categories_data:
            categories_id = categories_data["id"]

        else:
            cursor.execute("""
                INSERT INTO categories
                (categories_name, user_id)
                VALUES (%s, %s)
            """, (categories_name, user_id))

            categories_id = cursor.lastrowid

        # 3. Find product for this user
        cursor.execute("""
            SELECT id , is_active FROM product
            WHERE product_name = %s AND user_id = %s 
            LIMIT 1
        """, (product_name, user_id))

        product_data = cursor.fetchone()

        if product_data:
            product_id = product_data["id"]

            cursor.execute("""
                UPDATE product
        SET is_active = TRUE,
            qty = COALESCE(qty, 0) + %s
        WHERE id = %s AND user_id = %s
            """, (qty, product_id, user_id))

        else:
            cursor.execute("""
                INSERT INTO product
                (product_name, price, qty, categories_id, user_id, is_active)
                VALUES (%s, %s, %s, %s, %s, TRUE)
            """, (product_name, price, qty, categories_id, user_id))

            product_id = cursor.lastrowid

        # 4. Insert purchase record
        cursor.execute("""
            INSERT INTO purchase_item
            (supplier_id, product_id, purchase_date,
             qty, unit_cost, sub_total, user_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            supplier_id, product_id, purchase_date,
            qty, unit_cost, sub_total, user_id
        ))

        # 5. Update product prices
        cursor.execute("""
            UPDATE product
            SET buying_price = %s, selling_price = %s
            WHERE id = %s AND user_id = %s
        """, (unit_cost, unit_cost + 5, product_id, user_id))

        conn.commit()

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()

def view_purchase_item(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True)

    try:
        cursor.execute("""
            SELECT
                purchase_item.id AS purchase_id,
                supplier.name AS supplier,
                product.product_name AS product,
                purchase_item.purchase_date,
                purchase_item.qty AS quantity,
                purchase_item.unit_cost,
                purchase_item.sub_total AS subtotal
            FROM purchase_item

            LEFT JOIN supplier
                ON purchase_item.supplier_id = supplier.id
                AND supplier.user_id = purchase_item.user_id

            LEFT JOIN product
                ON purchase_item.product_id = product.id
                AND product.user_id = purchase_item.user_id

            WHERE purchase_item.user_id = %s
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()







def sales_item(user_id, name, address, phone_no,
               product_name, sale_date, qty, trascation_method):



    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True )

    try:
        if qty <= 0:
            return "Quantity must be greater than 0"

        # 1. Find customer for this user
        cursor.execute("""
            SELECT id FROM customer
            WHERE name = %s AND user_id = %s
        """, (name, user_id))

        customer_data = cursor.fetchone()

        if customer_data:
            customer_id = customer_data["id"]

        else:
            cursor.execute("""
                INSERT INTO customer
                (name, address, phone_no, user_id)
                VALUES (%s, %s, %s, %s)
            """, (name, address, phone_no, user_id))

            customer_id = cursor.lastrowid

        # 2. Find product for this user
        cursor.execute("""
            SELECT id, qty, selling_price
            FROM product
            WHERE product_name = %s AND user_id = %s AND is_active = TRUE
        """, (product_name, user_id))

        product_data = cursor.fetchone()

        if not product_data:
            return "This product is not available"

        product_id = product_data["id"]
        available_qty = product_data["qty"]
        selling_price_ = product_data["selling_price"]

        # 3. Check stock
        if available_qty < qty:
            return f"Insufficient stock. Available quantity: {available_qty}"

        # 4. Calculate total
        unit_cost = selling_price_
        sub_total = qty * unit_cost

        # 5. Deduct stock
        cursor.execute("""
            UPDATE product
            SET qty = qty - %s
            WHERE id = %s AND user_id = %s
        """, (qty, product_id, user_id))

        # 6. Insert sales record
        cursor.execute("""
            INSERT INTO sales_item
            (customer_id, product_id, sale_date,
             qty, unit_cost, sub_total, trascation_method, user_id)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s)
        """, (
            customer_id, product_id, sale_date,
            qty, unit_cost, sub_total, trascation_method, user_id
        ))

        conn.commit()
        return "Sale added successfully"

    except Exception:
        conn.rollback()
        raise

    finally:
        cursor.close()
        conn.close()


def view_sales_item(user_id):
    conn = get_connection()
    cursor = conn.cursor(dictionary=True , buffered=True)

    try:
        cursor.execute("""
            SELECT
                sales_item.id AS sales_id,
                customer.name AS customer_name,
                customer.address AS customer_address,
                customer.phone_no AS customer_phone_no,
                product.product_name AS product,
                sales_item.sale_date,
                sales_item.qty AS quantity,
                sales_item.unit_cost,
                sales_item.sub_total AS subtotal,
                sales_item.trascation_method

            FROM sales_item

            LEFT JOIN customer
                ON sales_item.customer_id = customer.id
                AND customer.user_id = sales_item.user_id

            LEFT JOIN product
                ON sales_item.product_id = product.id
                AND product.user_id = sales_item.user_id

            WHERE sales_item.user_id = %s
        """, (user_id,))

        return cursor.fetchall()

    finally:
        cursor.close()
        conn.close()



