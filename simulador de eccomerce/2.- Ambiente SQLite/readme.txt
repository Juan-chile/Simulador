0) Instalar "DB Browser for SQLite" - link para descarga https://sqlitebrowser.org/
1) En SQLite, en la pestaña "new database", crear Base Datos "simulador" y dejarla en la carpeta "2.- Ambiente SQLite"
2) copiar el contenido del script "create_tables.sql" en la pestaña "execute SQL" de SQLite y ejecutar
3) en SQLite seleccionar "file", "import" , "Table from CSV file..." buscar los archivos CSV en la carpeta "1.- Generadores de datos aleatorios" una vez que elija el archivo en la pestaña "advanced" tickee donde dice "disable data type detection" marquelo. ejecutar OK, esto hagalo para cada tabla

--------------------------------------------------------
en SQLite:
1) se creara database "simulador"
2) se crearan las tablas:
- customers
- products
- orders
- order_items
- marketing_campaigns
3) se cargaran los datos en las tablas correspondientes.