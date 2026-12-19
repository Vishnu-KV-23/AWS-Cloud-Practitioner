import sqlite3
db = sqlite3.connect(":memory:")
db.executescript('''
CREATE TABLE orders(order_id INTEGER, buyer TEXT);
CREATE TABLE items(order_id INTEGER, qty INTEGER);
INSERT INTO orders VALUES (1, 'Mina');
INSERT INTO items VALUES (1, 2), (1, 3);
''')
sql = '''SELECT buyer, SUM(qty) FROM orders
         JOIN items USING(order_id) GROUP BY buyer'''
print(db.execute(sql).fetchone())
db.close()
