"""
Sistema de Notificaciones Empresariales - CON PATRONES DE DISEÑO
Implementa: Factory Method, Abstract Factory, Prototype y Builder
"""

from abc import ABC, abstractmethod
from copy import deepcopy
from typing import Dict, List, Optional


# ============================================================================
# PATRÓN 1: FACTORY METHOD
# Resuelve: Creación de diferentes tipos de notificaciones sin código duplicado
# ============================================================================

class Notification(ABC):
    """Producto abstracto - Base para todas las notificaciones"""

    def __init__(self):
        self.type: str = ""
        self.priority: str = "normal"
        self.metadata: Dict = {}

    @abstractmethod
    def format_content(self) -> str:
        """Formatear contenido según el tipo de notificación"""
        pass

    @abstractmethod
    def validate(self) -> bool:
        """Validar que la notificación tiene los datos requeridos"""
        pass

    def clone(self) -> 'Notification':
        """Método para clonar (usado por Prototype)"""
        return deepcopy(self)


class EmailNotification(Notification):
    """Producto concreto - Email"""

    def __init__(self):
        super().__init__()
        self.type = "email"
        self.recipient: str = ""
        self.subject: str = ""
        self.body: str = ""
        self.attachments: List[str] = []
        self.cc: List[str] = []
        self.bcc: List[str] = []

    def format_content(self) -> str:
        priority_prefix = "[URGENTE] " if self.priority == "high" else ""
        return f"{priority_prefix}{self.subject}"

    def validate(self) -> bool:
        return bool(self.recipient and self.subject and self.body)


class SMSNotification(Notification):
    """Producto concreto - SMS"""

    def __init__(self):
        super().__init__()
        self.type = "sms"
        self.phone: str = ""
        self.message: str = ""

    def format_content(self) -> str:
        prefix = "URGENTE: " if self.priority == "high" else ""
        # Limitar a 160 caracteres
        max_length = 150 if self.priority == "high" else 160
        return f"{prefix}{self.message[:max_length]}"

    def validate(self) -> bool:
        return bool(self.phone and self.message)


class PushNotification(Notification):
    """Producto concreto - Push"""

    def __init__(self):
        super().__init__()
        self.type = "push"
        self.user_id: str = ""
        self.title: str = ""
        self.message: str = ""
        self.icon: str = "default_icon.png"
        self.sound: str = "default_sound.mp3"

    def format_content(self) -> str:
        prefix = "⚠️ " if self.priority == "high" else ""
        if self.priority == "high":
            self.sound = "urgent_sound.mp3"
        return f"{prefix}{self.title}"

    def validate(self) -> bool:
        return bool(self.user_id and self.title and self.message)


class NotificationFactory(ABC):
    """Factory Method - Creator abstracto"""

    @abstractmethod
    def create_notification(self) -> Notification:
        """Factory Method: cada subclase decide qué tipo crear"""
        pass

    def send(self, notification: Notification) -> None:
        """Operación común que usa el factory method"""
        if notification.validate():
            notification.format_content()
            self._deliver(notification)
        else:
            print(f"Error: Notificación {notification.type} inválida")

    @abstractmethod
    def _deliver(self, notification: Notification) -> None:
        """Lógica específica de entrega"""
        pass


class EmailFactory(NotificationFactory):
    """Factory concreto para emails"""

    def create_notification(self) -> EmailNotification:
        return EmailNotification()

    def _deliver(self, notification: Notification) -> None:
        # Asegurarse de que tenemos un EmailNotification antes de usar atributos específicos
        if not isinstance(notification, EmailNotification):
            return
        email = notification
        print(f"\n{'='*50}")
        print(f"--- Enviando EMAIL ---")
        print(f"Para: {email.recipient}")
        print(f"Asunto: {email.format_content()}")
        print(f"Cuerpo: {email.body[:100]}...")
        if email.attachments:
            print(f"Adjuntos: {email.attachments}")


class SMSFactory(NotificationFactory):
    """Factory concreto para SMS"""

    def create_notification(self) -> SMSNotification:
        return SMSNotification()

    def _deliver(self, notification: Notification) -> None:
        # Asegurarse de que tenemos un SMSNotification antes de usar atributos específicos
        if not isinstance(notification, SMSNotification):
            return
        sms = notification
        print(f"\n{'='*50}")
        print(f"📱 Enviando SMS")
        print(f"Teléfono: {sms.phone}")
        print(f"Mensaje: {sms.format_content()}")


class PushFactory(NotificationFactory):
    """Factory concreto para push notifications"""

    def create_notification(self) -> PushNotification:
        return PushNotification()

    def _deliver(self, notification: Notification) -> None:
        # Asegurarse de que tenemos un PushNotification antes de usar atributos específicos
        if not isinstance(notification, PushNotification):
            return
        push = notification
        print(f"\n{'='*50}")
        print(f"--- Enviando PUSH ---")
        print(f"Usuario: {push.user_id}")
        print(f"Título: {push.format_content()}")
        print(f"Mensaje: {push.message}")
        print(f"Sonido: {push.sound}")
        print(f"Prioridad: {push.priority}")
        print(f"{'='*50}\n")
        print(f"\n{'='*50}")
        print(f"--- Enviando PUSH ---")
        print(f"Usuario: {notification.user_id}")
        print(f"Título: {notification.format_content()}")
        print(f"Mensaje: {notification.message}")
        print(f"Sonido: {notification.sound}")
        print(f"Prioridad: {notification.priority}")
        print(f"{'='*50}\n")


# ============================================================================
# PATRÓN 2: ABSTRACT FACTORY
# Resuelve: Crear familias de notificaciones relacionadas (iOS vs Android, etc.)
# ============================================================================

class NotificationPlatformFactory(ABC):
    """Abstract Factory - Crea familias de notificaciones"""

    @abstractmethod
    def create_email(self) -> EmailNotification:
        pass

    @abstractmethod
    def create_push(self) -> PushNotification:
        pass

    @abstractmethod
    def create_sms(self) -> SMSNotification:
        pass


class IOSNotificationFactory(NotificationPlatformFactory):
    """Factory concreto para notificaciones iOS"""

    def create_email(self) -> EmailNotification:
        email = EmailNotification()
        email.metadata['platform'] = 'iOS'
        email.metadata['format'] = 'rich_html'
        return email

    def create_push(self) -> PushNotification:
        push = PushNotification()
        push.metadata['platform'] = 'iOS'
        push.metadata['service'] = 'APNS'
        push.sound = "ios_notification.caf"
        push.icon = "AppIcon"
        return push

    def create_sms(self) -> SMSNotification:
        sms = SMSNotification()
        sms.metadata['platform'] = 'iOS'
        return sms


class AndroidNotificationFactory(NotificationPlatformFactory):
    """Factory concreto para notificaciones Android"""

    def create_email(self) -> EmailNotification:
        email = EmailNotification()
        email.metadata['platform'] = 'Android'
        email.metadata['format'] = 'markdown'
        return email

    def create_push(self) -> PushNotification:
        push = PushNotification()
        push.metadata['platform'] = 'Android'
        push.metadata['service'] = 'FCM'
        push.sound = "notification_sound.mp3"
        push.icon = "ic_notification"
        return push

    def create_sms(self) -> SMSNotification:
        sms = SMSNotification()
        sms.metadata['platform'] = 'Android'
        return sms


class WebNotificationFactory(NotificationPlatformFactory):
    """Factory concreto para notificaciones Web"""

    def create_email(self) -> EmailNotification:
        email = EmailNotification()
        email.metadata['platform'] = 'Web'
        email.metadata['format'] = 'html5'
        return email

    def create_push(self) -> PushNotification:
        push = PushNotification()
        push.metadata['platform'] = 'Web'
        push.metadata['service'] = 'Web Push API'
        push.sound = "web_notification.mp3"
        push.icon = "favicon.png"
        return push

    def create_sms(self) -> SMSNotification:
        sms = SMSNotification()
        sms.metadata['platform'] = 'Web'
        return sms


# ============================================================================
# PATRÓN 3: PROTOTYPE
# Resuelve: Clonar plantillas predefinidas en lugar de recrearlas
# ============================================================================

class NotificationRegistry:
    """Registro de prototipos - almacena plantillas predefinidas"""

    def __init__(self):
        self._prototypes: Dict[str, Notification] = {}
        self._initialize_prototypes()

    def _initialize_prototypes(self):
        """Crear plantillas predefinidas"""

        # Plantilla de email de marketing
        marketing_email = EmailNotification()
        marketing_email.subject = "🎉 ¡Oferta Especial para ti!"
        marketing_email.body = """Hola {name},

Tenemos una oferta exclusiva solo para ti.
Aprovecha un 50% de descuento en todos nuestros productos.

¡No dejes pasar esta oportunidad!

Saludos,
Equipo de Marketing"""
        marketing_email.attachments = ["offer_banner.jpg"]
        marketing_email.bcc = ["marketing@empresa.com"]
        marketing_email.priority = "normal"
        self._prototypes['marketing_email'] = marketing_email

        # Plantilla de email de bienvenida
        welcome_email = EmailNotification()
        welcome_email.subject = "¡Bienvenido a nuestra plataforma!"
        welcome_email.body = """Hola {name},

¡Bienvenido a nuestra plataforma!
Estamos emocionados de tenerte con nosotros.

Para comenzar, te recomendamos:
1. Completa tu perfil
2. Explora nuestras funcionalidades
3. Únete a nuestra comunidad

Saludos,
Equipo de Onboarding"""
        welcome_email.attachments = ["welcome_guide.pdf"]
        welcome_email.bcc = ["onboarding@empresa.com"]
        welcome_email.priority = "high"
        self._prototypes['welcome_email'] = welcome_email

        # Plantilla de SMS de verificación
        verification_sms = SMSNotification()
        verification_sms.message = "Tu código de verificación es: {code}"
        verification_sms.priority = "high"
        self._prototypes['verification_sms'] = verification_sms

        # Plantilla de push de actualización
        update_push = PushNotification()
        update_push.title = "Nueva actualización"
        update_push.message = "Hay nuevas características disponibles"
        update_push.priority = "normal"
        self._prototypes['update_push'] = update_push

    def register_prototype(self, name: str, prototype: Notification):
        """Registrar una nueva plantilla"""
        self._prototypes[name] = prototype

    def get_prototype(self, name: str) -> Optional[Notification]:
        """Obtener clon de una plantilla"""
        prototype = self._prototypes.get(name)
        return prototype.clone() if prototype else None

    def list_prototypes(self) -> List[str]:
        """Listar todas las plantillas disponibles"""
        return list(self._prototypes.keys())


# ============================================================================
# PATRÓN 4: BUILDER
# Resuelve: Construcción paso a paso de notificaciones complejas
# ============================================================================

class NotificationBuilder(ABC):
    """Builder abstracto"""

    def __init__(self):
        self.reset()

    @abstractmethod
    def reset(self) -> None:
        """Reiniciar el builder"""
        pass

    @abstractmethod
    def set_recipient(self, recipient: str) -> 'NotificationBuilder':
        pass

    @abstractmethod
    def set_content(self, content: str) -> 'NotificationBuilder':
        pass

    @abstractmethod
    def set_priority(self, priority: str) -> 'NotificationBuilder':
        pass

    @abstractmethod
    def build(self) -> Notification:
        pass


class EmailBuilder(NotificationBuilder):
    """Builder concreto para emails complejos"""

    def reset(self):
        self._email = EmailNotification()

    def set_recipient(self, recipient: str) -> 'EmailBuilder':
        self._email.recipient = recipient
        return self

    def set_subject(self, subject: str) -> 'EmailBuilder':
        self._email.subject = subject
        return self

    def set_content(self, content: str) -> 'EmailBuilder':
        self._email.body = content
        return self

    def set_intro(self, intro: str) -> 'EmailBuilder':
        """Agregar introducción"""
        if not self._email.body:
            self._email.body = intro
        else:
            self._email.body = f"{intro}\n\n{self._email.body}"
        return self

    def set_main_content(self, content: str) -> 'EmailBuilder':
        """Agregar contenido principal"""
        if not self._email.body:
            self._email.body = content
        else:
            self._email.body = f"{self._email.body}\n\n{content}"
        return self

    def set_conclusion(self, conclusion: str) -> 'EmailBuilder':
        """Agregar conclusión"""
        if self._email.body:
            self._email.body = f"{self._email.body}\n\n{conclusion}"
        else:
            self._email.body = conclusion
        return self

    def add_attachment(self, filename: str) -> 'EmailBuilder':
        self._email.attachments.append(filename)
        return self

    def add_cc(self, email: str) -> 'EmailBuilder':
        self._email.cc.append(email)
        return self

    def add_bcc(self, email: str) -> 'EmailBuilder':
        self._email.bcc.append(email)
        return self

    def set_priority(self, priority: str) -> 'EmailBuilder':
        self._email.priority = priority
        return self

    def build(self) -> EmailNotification:
        email = self._email
        self.reset()
        return email


class EmailDirector:
    """Director - conoce las recetas para construir tipos específicos"""

    def __init__(self, builder: EmailBuilder):
        self._builder = builder

    def build_simple_email(self, recipient: str, subject: str, body: str) -> EmailNotification:
        """Receta para email simple"""
        return (self._builder
                .set_recipient(recipient)
                .set_subject(subject)
                .set_content(body)
                .build())

    def build_report_email(self, recipient: str, report_name: str,
                           intro: str, content: str, attachments: List[str]) -> EmailNotification:
        """Receta para email de reporte"""
        builder = (self._builder
                   .set_recipient(recipient)
                   .set_subject(f"Reporte: {report_name}")
                   .set_intro(intro)
                   .set_main_content(content)
                   .set_conclusion("Quedamos atentos a cualquier duda.")
                   .set_priority("normal"))

        for attachment in attachments:
            builder.add_attachment(attachment)

        return builder.build()

    def build_urgent_email(self, recipient: str, subject: str, message: str) -> EmailNotification:
        """Receta para email urgente"""
        return (self._builder
                .set_recipient(recipient)
                .set_subject(subject)
                .set_intro("ASUNTO URGENTE:")
                .set_main_content(message)
                .set_conclusion("Por favor, responder a la brevedad.")
                .set_priority("high")
                .build())


# ============================================================================
# SISTEMA PRINCIPAL
# ============================================================================

class NotificationSystem:
    """Sistema principal que utiliza todos los patrones"""

    def __init__(self):
        self.registry = NotificationRegistry()
        self.email_factory = EmailFactory()
        self.sms_factory = SMSFactory()
        self.push_factory = PushFactory()

    def send_notification(self, notification: Notification):
        """Enviar notificación usando el factory apropiado"""
        if isinstance(notification, EmailNotification):
            self.email_factory.send(notification)
        elif isinstance(notification, SMSNotification):
            self.sms_factory.send(notification)
        elif isinstance(notification, PushNotification):
            self.push_factory.send(notification)


def main():
    """Demostración de todos los patrones"""
    system = NotificationSystem()

    print("="*70)
    print("SISTEMA DE NOTIFICACIONES CON PATRONES DE DISEÑO")
    print("="*70)

    # ========================================================================
    # PATRÓN 1: FACTORY METHOD
    # ========================================================================
    print("\n🏭 PATRÓN 1: FACTORY METHOD")
    print("-" * 70)

    # Crear notificaciones usando factories
    email_factory = EmailFactory()
    email = email_factory.create_notification()
    email.recipient = "usuario@ejemplo.com"
    email.subject = "Reunión importante"
    email.body = "Recordatorio de reunión mañana a las 10am"
    email.priority = "high"
    system.send_notification(email)

    sms_factory = SMSFactory()
    sms = sms_factory.create_notification()
    sms.phone = "+52123456789"
    sms.message = "Tu código de verificación es: 123456"
    sms.priority = "high"
    system.send_notification(sms)

    # ========================================================================
    # PATRÓN 2: ABSTRACT FACTORY
    # ========================================================================
    print("\n🏭 PATRÓN 2: ABSTRACT FACTORY (Familias de productos)")
    print("-" * 70)

    # Crear notificaciones para iOS
    ios_factory = IOSNotificationFactory()
    ios_push = ios_factory.create_push()
    ios_push.user_id = "user_ios_123"
    ios_push.title = "Notificación iOS"
    ios_push.message = "Esta es una notificación optimizada para iOS"
    ios_push.priority = "normal"
    print(
        f"🍎 Plataforma: {ios_push.metadata['platform']}, Servicio: {ios_push.metadata['service']}")
    system.send_notification(ios_push)

    # Crear notificaciones para Android
    android_factory = AndroidNotificationFactory()
    android_push = android_factory.create_push()
    android_push.user_id = "user_android_456"
    android_push.title = "Notificación Android"
    android_push.message = "Esta es una notificación optimizada para Android"
    android_push.priority = "normal"
    print(
        f"🤖 Plataforma: {android_push.metadata['platform']}, Servicio: {android_push.metadata['service']}")
    system.send_notification(android_push)

    # ========================================================================
    # PATRÓN 3: PROTOTYPE
    # ========================================================================
    print("\n🐑 PATRÓN 3: PROTOTYPE (Clonación de plantillas)")
    print("-" * 70)

    print("Plantillas disponibles:", system.registry.list_prototypes())

    # Usar plantilla de marketing
    marketing1 = system.registry.get_prototype('marketing_email')
    if not marketing1:
        print("Plantilla 'marketing_email' no encontrada")
    elif isinstance(marketing1, EmailNotification):
        marketing1.recipient = "cliente1@ejemplo.com"
        marketing1.body = marketing1.body.format(name="Juan")
        system.send_notification(marketing1)
    else:
        print("Plantilla 'marketing_email' encontrada pero no es un EmailNotification")

    marketing2 = system.registry.get_prototype('marketing_email')
    if not marketing2:
        print("Plantilla 'marketing_email' no encontrada")
    elif isinstance(marketing2, EmailNotification):
        marketing2.recipient = "cliente2@ejemplo.com"
        marketing2.body = marketing2.body.format(name="María")
        system.send_notification(marketing2)
    else:
        print("Plantilla 'marketing_email' encontrada pero no es un EmailNotification")

    # Usar plantilla de bienvenida
    welcome = system.registry.get_prototype('welcome_email')
    if not welcome:
        print("Plantilla 'welcome_email' no encontrada")
    elif isinstance(welcome, EmailNotification):
        welcome.recipient = "nuevo@ejemplo.com"
        welcome.body = welcome.body.format(name="Carlos")
        system.send_notification(welcome)
    else:
        print("Plantilla 'welcome_email' encontrada pero no es un EmailNotification")

    # ========================================================================
    # PATRÓN 4: BUILDER
    # ========================================================================
    print("\n🔨 PATRÓN 4: BUILDER (Construcción paso a paso)")
    print("-" * 70)

    # Construcción manual paso a paso
    builder = EmailBuilder()
    complex_email = (builder
                     .set_recipient("cliente@ejemplo.com")
                     .set_subject("Reporte Mensual")
                     .set_intro("Estimado cliente,")
                     .set_main_content("Adjunto encontrará el reporte mensual de actividades.")
                     .set_conclusion("Quedamos atentos a cualquier duda.")
                     .add_attachment("reporte_mensual.pdf")
                     .add_attachment("graficas.xlsx")
                     .set_priority("normal")
                     .build())
    system.send_notification(complex_email)

    # Usando Director con recetas predefinidas
    director = EmailDirector(builder)

    report_email = director.build_report_email(
        recipient="jefe@ejemplo.com",
        report_name="Ventas Q4",
        intro="Estimado Director,",
        content="Presentamos los resultados del cuarto trimestre con un incremento del 15%.",
        attachments=["ventas_q4.pdf", "comparativa.xlsx"]
    )
    system.send_notification(report_email)

    urgent_email = director.build_urgent_email(
        recipient="soporte@ejemplo.com",
        subject="Incidente Crítico en Producción",
        message="Se ha detectado un error crítico que afecta a todos los usuarios."
    )
    system.send_notification(urgent_email)

    print("\n" + "="*70)
    print("✅ DEMOSTRACIÓN COMPLETADA")
    print("="*70)
    print("\nRESUMEN DE PATRONES APLICADOS:")
    print("1. ✓ Factory Method: Creación de diferentes tipos de notificaciones")
    print("2. ✓ Abstract Factory: Familias de notificaciones por plataforma")
    print("3. ✓ Prototype: Clonación de plantillas predefinidas")
    print("4. ✓ Builder: Construcción paso a paso de emails complejos")


if __name__ == "__main__":
    main()
