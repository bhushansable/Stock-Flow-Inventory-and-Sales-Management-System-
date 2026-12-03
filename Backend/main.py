

import sqlite3

DB = 'inventory_sales_data.db'

conn = sqlite3.connect(DB)

cursor = conn.cursor()



conn.commit()

# user table
cursor.execute('''
                CREATE TABLE IF NOT EXISTS user(
                id INTEGER PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                email TEXT NOT NULL,
                password TEXT NOT NULL
                )
                 ''')


def register_user(name,email,password):

    with sqlite3.connect(DB) as conn :
         cursor = conn.cursor()
         
         cursor.execute(''' 
                   INSERT INTO user (name, email, password)
                   VALUES (?,?,?)
                   ''',(name,email,password)
                   )

         conn.commit()


def verify_user(email,password):

     with sqlite3.connect(DB) as conn:
          cursor = conn.cursor()

          cursor.execute(''' 
                        SELECT id,email , password FROM user
                        WHERE email = ? AND password = ?
                        ''',(email,password)
                        )

          result = cursor.fetchone()

          if result:
            return {
                "id": result[0],
                "name": result[1],
                "email": result[2]
            }

          return None



# supplier table
cursor.execute('''
                CREATE TABLE IF NOT EXISTS supplier(
                id INTEGER PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                email TEXT NOT NULL,
                address VARCHAR(100),
                phone_no INTEGER NOT NULL,
                user_id INTEGER NOT NULL,

                FOREIGN KEY(user_id) REFERENCES user(id)
                )
                 ''')


def get_supplier(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM supplier
            WHERE user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_supplier(supplier_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM supplier
            WHERE id = ? AND user_id = ?
        """, (supplier_id, user_id))

        conn.commit()
        return cursor.rowcount > 0
     

# customer table
cursor.execute('''
                CREATE TABLE IF NOT EXISTS customer(
                id INTEGER PRIMARY KEY,
                name VARCHAR(50) NOT NULL,
                address VARCHAR(100),
                phone_no TEXT NOT NULL,
                user_id INTEGER NOT NULL,
                
                FOREIGN KEY(user_id) REFERENCES user(id)
                )
                 ''')



def get_customer(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM customer
            WHERE user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_customer(customer_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM customer
            WHERE id = ? AND user_id = ?
        """, (customer_id, user_id))

        conn.commit()
        return cursor.rowcount > 0

# product table
cursor.execute('''
                CREATE TABLE IF NOT EXISTS product(
                id INTEGER PRIMARY KEY,
                product_name VARCHAR(50),
                price INTEGER NOT NULL,
                qty INTEGER ,
                selling_price INTEGER,
                buying_price INTEGER,
                categories_id INTEGER,
                user_id INTEGER NOT NULL,
                FOREIGN KEY ( categories_id ) REFERENCES categories(id),
                FOREIGN KEY(user_id) REFERENCES user(id)
                )
                 ''')



def get_product(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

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
            JOIN categories
                ON product.categories_id = categories.id
                AND categories.user_id = product.user_id
            WHERE product.user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_product(product_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM product
            WHERE id = ? AND user_id = ?
        """, (product_id, user_id))

        conn.commit()
        return cursor.rowcount > 0
     

# categories table
cursor.execute('''
                CREATE TABLE IF NOT EXISTS categories(
                id INTEGER PRIMARY KEY,
                categories_name VARCHAR(50),
                user_id INTEGER NOT NULL,
                FOREIGN KEY(user_id) REFERENCES user(id)
                )
                 ''')



def get_categories(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT * FROM categories
            WHERE user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_categories(categories_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM categories
            WHERE id = ? AND user_id = ?
        """, (categories_id, user_id))

        conn.commit()
        return cursor.rowcount > 0
    
#purchase_item


cursor.execute("""
    CREATE TABLE IF NOT EXISTS purchase_item(
        id INTEGER PRIMARY KEY,
        supplier_id INTEGER,
        product_id INTEGER ,
        purchase_date TEXT DEFAULT (DATE('now')),
        qty INTEGER NOT NULL CHECK(qty > 0),
        unit_cost INTEGER NOT NULL CHECK(unit_cost >= 0),
        sub_total INTEGER NOT NULL,
        user_id INTEGER NOT NULL,
                        
        

        FOREIGN KEY (supplier_id) REFERENCES supplier(id),
        FOREIGN KEY (product_id) REFERENCES product(id),
        FOREIGN KEY(user_id) REFERENCES user(id)
)
""")


def purchase_item(user_id, name, email, address, phone_no,
                  categories_name, product_name, price,
                  purchase_date, qty, unit_cost):

    sub_total = qty * unit_cost

    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        # 1. Find supplier for this user
        cursor.execute("""
            SELECT id FROM supplier
            WHERE name = ? AND user_id = ?
        """, (name, user_id))

        supplier_data = cursor.fetchone()

        if supplier_data:
            supplier_id = supplier_data[0]

        else:
            cursor.execute("""
                INSERT INTO supplier
                (name, email, address, phone_no, user_id)
                VALUES (?, ?, ?, ?, ?)
            """, (name, email, address, phone_no, user_id))

            supplier_id = cursor.lastrowid

        # 2. Find category for this user
        cursor.execute("""
            SELECT id FROM categories
            WHERE categories_name = ? AND user_id = ?
        """, (categories_name, user_id))

        categories_data = cursor.fetchone()

        if categories_data:
            categories_id = categories_data[0]

        else:
            cursor.execute("""
                INSERT INTO categories
                (categories_name, user_id)
                VALUES (?, ?)
            """, (categories_name, user_id))

            categories_id = cursor.lastrowid

        # 3. Find product for this user
        cursor.execute("""
            SELECT id FROM product
            WHERE product_name = ? AND user_id = ?
        """, (product_name, user_id))

        product_data = cursor.fetchone()

        if product_data:
            product_id = product_data[0]

            cursor.execute("""
                UPDATE product
                SET qty = qty + ?
                WHERE id = ? AND user_id = ?
            """, (qty, product_id, user_id))

        else:
            cursor.execute("""
                INSERT INTO product
                (product_name, price, qty, categories_id, user_id)
                VALUES (?, ?, ?, ?, ?)
            """, (product_name, price, qty, categories_id, user_id))

            product_id = cursor.lastrowid

        # 4. Insert purchase record
        cursor.execute("""
            INSERT INTO purchase_item
            (supplier_id, product_id, purchase_date,
             qty, unit_cost, sub_total, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            supplier_id, product_id, purchase_date,
            qty, unit_cost, sub_total, user_id
        ))

        # 5. Update product prices
        cursor.execute("""
            UPDATE product
            SET buying_price = ?, selling_price = ?
            WHERE id = ? AND user_id = ?
        """, (unit_cost, unit_cost + 5, product_id, user_id))

        conn.commit()
         



def view_purchase_item(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                purchase_item.id,
                supplier.name,
                product.product_name,
                purchase_item.purchase_date,
                purchase_item.qty,
                purchase_item.unit_cost,
                purchase_item.sub_total

            FROM purchase_item

            LEFT JOIN supplier
                ON purchase_item.supplier_id = supplier.id
                AND supplier.user_id = purchase_item.user_id

            LEFT JOIN product
                ON purchase_item.product_id = product.id
                AND product.user_id = purchase_item.user_id

            WHERE purchase_item.user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_purchase_item(purchase_item_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM purchase_item
            WHERE id = ? AND user_id = ?
        """, (purchase_item_id, user_id))

        conn.commit()
        return cursor.rowcount > 0
          

cursor.execute("""
    CREATE TABLE IF NOT EXISTS sales_item(
        id INTEGER PRIMARY KEY,
        customer_id INTEGER NOT NULL,
        product_id INTEGER NOT NULL,
        sale_date TEXT DEFAULT (DATE('now')),
        qty INTEGER NOT NULL CHECK(qty > 0),
        unit_cost INTEGER NOT NULL CHECK(unit_cost >= 0),
        sub_total INTEGER NOT NULL,
        trascation_method TEXT,
        user_id INTEGER NOT NULL,

        

        FOREIGN KEY (customer_id) REFERENCES customer(id),
        FOREIGN KEY (product_id) REFERENCES product(id),
        FOREIGN KEY(user_id) REFERENCES user(id)
)
""")




def sales_item(user_id, name, address, phone_no,
               product_name, sale_date, qty ,trascation_method):

    if qty <= 0:
        return "Quantity must be greater than 0"

    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        # 1. Find customer for this user
        cursor.execute("""
            SELECT id FROM customer
            WHERE name = ? AND user_id = ?
        """, (name, user_id))

        customer_data = cursor.fetchone()

        if customer_data:
            customer_id = customer_data[0]

        else:
            cursor.execute("""
                INSERT INTO customer
                (name, address, phone_no, user_id)
                VALUES (?, ?, ?, ?)
            """, (name, address, phone_no, user_id))

            customer_id = cursor.lastrowid

        # 2. Find product for this user
        cursor.execute("""
            SELECT id, qty, selling_price
            FROM product
            WHERE product_name = ? AND user_id = ?
        """, (product_name, user_id))

        product_data = cursor.fetchone()

        if not product_data:
            return "This product is not available"

        product_id = product_data[0]
        available_qty = product_data[1]
        selling_price_ = product_data[2]

        # 3. Check stock
        if available_qty < qty:
            return f"Insufficient stock. Available quantity: {available_qty}"

        # 4. Calculate total
        unit_cost = selling_price_
        sub_total = qty * unit_cost

        # 5. Deduct stock
        cursor.execute("""
            UPDATE product
            SET qty = qty - ?
            WHERE id = ? AND user_id = ?
        """, (qty, product_id, user_id))

        # 6. Insert sales record
        cursor.execute("""
            INSERT INTO sales_item
            (customer_id, product_id, sale_date,
             qty, unit_cost, sub_total, trascation_method, user_id)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            customer_id, product_id, sale_date,
            qty, unit_cost, sub_total, trascation_method , user_id
        ))

        conn.commit()

        return "Sale added successfully"

    

def view_sales_item(user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            SELECT
                sales_item.id,
                customer.name,
                customer.address,
                customer.phone_no,
                product.product_name,
                sales_item.sale_date,
                sales_item.qty,
                sales_item.unit_cost,
                sales_item.sub_total

            FROM sales_item

            LEFT JOIN customer
                ON sales_item.customer_id = customer.id
                AND customer.user_id = sales_item.user_id

            LEFT JOIN product
                ON sales_item.product_id = product.id
                AND product.user_id = sales_item.user_id

            WHERE sales_item.user_id = ?
        """, (user_id,))

        return cursor.fetchall()


def delete_sales_item(sales_item_id, user_id):
    with sqlite3.connect(DB) as conn:
        cursor = conn.cursor()

        cursor.execute("""
            DELETE FROM sales_item
            WHERE id = ? AND user_id = ?
        """, (sales_item_id, user_id))

        conn.commit()
        return cursor.rowcount > 0

     






 