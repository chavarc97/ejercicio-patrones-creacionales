## Justificación de la Implementación

### 1. **Factory Method**

* **Problema que resuelve**: Código duplicado para crear diferentes tipos de notificaciones (email, SMS, push)
* **Por qué**: Encapsula la lógica de creación específica de cada tipo, eliminando los métodos `create_email_notification`, `create_sms_notification`, etc.

### 2. **Abstract Factory**

* **Problema que resuelve**: No hay manera de crear familias de notificaciones relacionadas (iOS vs Android, Marketing vs Transaccional)
* **Por qué**: Permite crear variantes consistentes sin modificar el código cliente

### 3. **Prototype**

* **Problema que resuelve**: Plantillas duplicadas (marketing, bienvenida) y dificultad para clonar configuraciones
* **Por qué**: Permite clonar notificaciones predefinidas en lugar de recrearlas manualmente

### 4. **Builder**

* **Problema que resuelve**: Construcción compleja de emails con múltiples parámetros opcionales
* **Por qué**: Permite construir notificaciones paso a paso de forma legible y flexible
