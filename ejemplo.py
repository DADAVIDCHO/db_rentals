from graphviz import Digraph

# Crear el diagrama
dot = Digraph(comment='Arquitectura Página de Proveedores')

# Nodos de usuario y frontend
dot.node('U', 'Usuario', shape='box', style='filled', color='lightblue')
dot.node('F', 'Frontend\nHTML/CSS/JS o React', shape='box', style='filled', color='lightgreen')
dot.node('B', 'Backend API\n(Node.js, Flask, Django)', shape='box', style='filled', color='lightyellow')
dot.node('DB', 'Base de Datos\n(MySQL, PostgreSQL, MongoDB)', shape='cylinder', style='filled', color='lightgrey')

# Nodos de tablas
dot.node('T1', 'Tabla: Proveedores\nid, nombre, contacto, email, ubicación, descripción', shape='box', style='rounded,filled', color='white')
dot.node('T2', 'Tabla: Productos\nid, id_proveedor, nombre, descripción, precio, imagen', shape='box', style='rounded,filled', color='white')
dot.node('T3', 'Tabla: Imágenes\nid, id_proveedor, url_imagen, descripción', shape='box', style='rounded,filled', color='white')

# Relaciones principales
dot.edges([('U', 'F'), ('F', 'B'), ('B', 'DB')])
dot.edge('DB', 'T1')
dot.edge('DB', 'T2')
dot.edge('DB', 'T3')

# Guardar y mostrar
file_path = '/mnt/data/arquitectura_proveedores'
dot.render(file_path, format='png', cleanup=True)
file_path + '.png'
