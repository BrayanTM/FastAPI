# FastAPI - Proyecto de API REST

## 📋 Descripción

Este proyecto es una API REST construida con FastAPI que implementa funcionalidades de gestión de usuarios y productos, con diferentes sistemas de autenticación (básica y JWT). El proyecto incluye múltiples routers modulares y sirve archivos estáticos.

## 🚀 Características

- **Gestión de Usuarios**: CRUD completo para usuarios
- **Gestión de Productos**: Endpoints para productos
- **Autenticación Básica**: Sistema de autenticación simple con OAuth2
- **Autenticación JWT**: Sistema de autenticación avanzado con tokens JWT
- **Archivos Estáticos**: Servicio de archivos estáticos
- **Documentación Automática**: Swagger UI y ReDoc incluidos por defecto

## 🛠️ Tecnologías Utilizadas

- **FastAPI**: Framework web moderno y rápido para construir APIs
- **Pydantic**: Validación de datos usando anotaciones de tipo de Python
- **JWT (PyJWT)**: Autenticación basada en tokens JSON Web Tokens
- **Bcrypt/Passlib**: Hash de contraseñas seguro
- **Uvicorn**: Servidor ASGI de alto rendimiento
- **Python 3.12**: Lenguaje de programación

## 📦 Instalación

### Requisitos Previos

- Python 3.12 o superior
- pip (gestor de paquetes de Python)

### Pasos de Instalación

1. **Clonar el repositorio**
```bash
git clone <url-del-repositorio>
cd FastAPI
```

2. **Crear un entorno virtual (recomendado)**
```bash
python -m venv venv
source venv/bin/activate  # En Linux/Mac
# o
venv\Scripts\activate  # En Windows
```

3. **Instalar dependencias**
```bash
pip install -r requirements.txt
```

## 🎯 Uso

### Iniciar el servidor

```bash
uvicorn main:app --reload
```

El servidor estará disponible en: `http://127.0.0.1:8000`

### Acceder a la documentación

- **Swagger UI**: `http://127.0.0.1:8000/docs`
- **ReDoc**: `http://127.0.0.1:8000/redoc`

## 📚 Estructura del Proyecto

```
FastAPI/
├── main.py                          # Aplicación principal de FastAPI
├── requirements.txt                  # Dependencias del proyecto
├── README.md                         # Documentación del proyecto
├── routers/                          # Módulos de routers
│   ├── users.py                     # Router de gestión de usuarios
│   ├── products.py                  # Router de gestión de productos
│   ├── basic_auth_users.py          # Router de autenticación básica
│   └── jwt_auth_users.py            # Router de autenticación JWT
└── static/                           # Archivos estáticos
    └── images/
        └── miwa.jpg
```

## 🔌 Endpoints Principales

### 1. **Endpoints Raíz**

#### `GET /`
Endpoint de bienvenida.

**Respuesta:**
```json
"Hola FastAPI!"
```

#### `GET /url`
Retorna la URL del curso.

**Respuesta:**
```json
{
  "url_curso": "https://mouredev.com/python"
}
```

### 2. **Usuarios (`/users`)**

#### `GET /users/`
Obtiene la lista de todos los usuarios.

**Respuesta:**
```json
[
  {
    "id": 1,
    "name": "John",
    "surname": "Doe",
    "age": 30,
    "url": "https://example.com/johndoe"
  }
]
```

#### `GET /users/{id}`
Obtiene un usuario por su ID.

**Parámetros:**
- `id` (int): ID del usuario

**Respuesta:**
```json
{
  "id": 1,
  "name": "John",
  "surname": "Doe",
  "age": 30,
  "url": "https://example.com/johndoe"
}
```

#### `POST /users/`
Crea un nuevo usuario.

**Body:**
```json
{
  "id": 4,
  "name": "Bob",
  "surname": "Johnson",
  "age": 35,
  "url": "https://example.com/bobjohnson"
}
```

**Respuesta:** `201 Created`

#### `PUT /users/`
Actualiza un usuario existente.

**Body:**
```json
{
  "id": 1,
  "name": "John Updated",
  "surname": "Doe",
  "age": 31,
  "url": "https://example.com/johndoe"
}
```

#### `DELETE /users/{id}`
Elimina un usuario por su ID.

**Parámetros:**
- `id` (int): ID del usuario a eliminar

**Respuesta:**
```json
{
  "message": "User deleted successfully"
}
```

### 3. **Productos (`/products`)**

#### `GET /products/`
Obtiene la lista de todos los productos.

**Respuesta:**
```json
[
  {
    "name": "Product 1",
    "price": 10.99,
    "is_offer": false
  }
]
```

#### `GET /products/{id}`
Obtiene un producto por su índice.

**Parámetros:**
- `id` (int): Índice del producto

### 4. **Autenticación Básica**

#### `POST /login`
Inicia sesión con autenticación básica.

**Body (form-data):**
- `username`: Nombre de usuario
- `password`: Contraseña

**Usuarios de prueba:**
- Username: `jose`, Password: `12345`
- Username: `alice`, Password: `54321` (usuario deshabilitado)

**Respuesta:**
```json
{
  "access_token": "jose",
  "token_type": "bearer"
}
```

#### `GET /users/me`
Obtiene información del usuario autenticado.

**Headers:**
- `Authorization: Bearer <token>`

**Respuesta:**
```json
{
  "username": "jose",
  "full_name": "Jose Brayan",
  "email": "jose@example.com",
  "disabled": false
}
```

### 5. **Autenticación JWT**

#### `POST /login`
Inicia sesión y obtiene un token JWT.

**Body (form-data):**
- `username`: Nombre de usuario
- `password`: Contraseña

**Usuarios de prueba:**
- Username: `jose`, Password: `123456`
- Username: `diego`, Password: `diego123` (usuario deshabilitado)

**Respuesta:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Nota:** El token expira en 1 minuto.

#### `GET /users/me`
Obtiene información del usuario autenticado mediante JWT.

**Headers:**
- `Authorization: Bearer <jwt_token>`

**Respuesta:**
```json
{
  "username": "jose",
  "full_name": "Jose Brayan",
  "email": "jose@example.com",
  "disabled": false
}
```

### 6. **Archivos Estáticos**

Los archivos estáticos se sirven desde `/static/`

Ejemplo: `http://127.0.0.1:8000/static/images/miwa.jpg`

## 🔐 Seguridad

### Autenticación Básica
- Utiliza OAuth2PasswordBearer
- Las contraseñas se almacenan en texto plano (solo para desarrollo)
- **NO usar en producción**

### Autenticación JWT
- Utiliza tokens JWT firmados con HS256
- Las contraseñas están hasheadas con bcrypt
- Los tokens expiran después de 1 minuto (configurable)
- Secret key: Generado con `openssl rand -hex 32`

**Configuración JWT:**
```python
ALGORITHM = "HS256"
ACCESS_TOKEN_DURATION = 1  # minutos
SECRET = "c969e2ee8f6ab78fd99eac5e02f11f46c9882d4c4f36ce775599063a6af91f33"
```

## 🧪 Pruebas

### Probar con curl

**Obtener usuarios:**
```bash
curl http://127.0.0.1:8000/users/
```

**Login con JWT:**
```bash
curl -X POST "http://127.0.0.1:8000/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=jose&password=123456"
```

**Acceder a usuario autenticado:**
```bash
curl -X GET "http://127.0.0.1:8000/users/me" \
  -H "Authorization: Bearer <tu-token-jwt>"
```

### Probar con Swagger UI

1. Visita `http://127.0.0.1:8000/docs`
2. Prueba los endpoints directamente desde la interfaz
3. Usa el botón "Authorize" para autenticarte

## 📝 Modelos de Datos

### User
```python
{
  "id": int,
  "name": str,
  "surname": str,
  "age": int,
  "url": str
}
```

### UserDB (con contraseña)
```python
{
  "username": str,
  "full_name": str,
  "email": str,
  "disabled": bool,
  "password": str  # Hasheada en JWT, texto plano en auth básica
}
```

### Product
```python
{
  "name": str,
  "price": float,
  "is_offer": bool
}
```

## ⚙️ Configuración

### Variables de Entorno (Opcional)

Puedes crear un archivo `.env` para configuraciones personalizadas:

```env
SECRET_KEY=tu-secret-key-personalizada
ACCESS_TOKEN_DURATION=30
```

## 🔧 Desarrollo

### Agregar nuevos routers

1. Crea un nuevo archivo en `routers/`
2. Define tu router con `APIRouter()`
3. Incluye el router en `main.py`:

```python
from routers import tu_nuevo_router
app.include_router(tu_nuevo_router.router)
```

### Generar hash de contraseña

Para generar contraseñas hasheadas con bcrypt:

```python
from passlib.context import CryptContext

crypt = CryptContext(schemes=["bcrypt"])
hashed = crypt.hash("mi_contraseña")
print(hashed)
```

## 📌 Notas Importantes

- Este proyecto es con **fines educativos**
- La autenticación básica no es segura para producción
- Las contraseñas en texto plano deben evitarse
- La base de datos es en memoria (se reinicia con cada ejecución)
- Considera usar una base de datos real para producción

## 🤝 Contribuciones

Las contribuciones son bienvenidas. Por favor:

1. Haz fork del proyecto
2. Crea una rama para tu feature (`git checkout -b feature/AmazingFeature`)
3. Commit tus cambios (`git commit -m 'Add some AmazingFeature'`)
4. Push a la rama (`git push origin feature/AmazingFeature`)
5. Abre un Pull Request

## 📄 Licencia

Este proyecto está bajo la Licencia MIT.

## 👨‍💻 Autor

- **Brayan TM** - [@BrayanTM](https://github.com/BrayanTM)

## 🔗 Enlaces Útiles

- [Documentación de FastAPI](https://fastapi.tiangolo.com/)
- [Tutorial de FastAPI](https://fastapi.tiangolo.com/tutorial/)
- [Curso de Python](https://mouredev.com/python)

## 📞 Soporte

Para soporte, crea un issue en el repositorio de GitHub.
