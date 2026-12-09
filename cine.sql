-- --------------------------------------------------------
-- Host:                         127.0.0.1
-- Versión del servidor:         11.8.9-MariaDB - MariaDB Server
-- SO del servidor:              Win64
-- HeidiSQL Versión:             12.22.0.7382
-- --------------------------------------------------------

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET NAMES utf8 */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;


-- Volcando estructura de base de datos para cine
CREATE DATABASE IF NOT EXISTS `cine` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci */;
USE `cine`;

-- Volcando estructura para tabla cine.auth_group
CREATE TABLE IF NOT EXISTS `auth_group` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(150) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.auth_group_permissions
CREATE TABLE IF NOT EXISTS `auth_group_permissions` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `group_id` int(11) NOT NULL,
  `permission_id` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.auth_permission
CREATE TABLE IF NOT EXISTS `auth_permission` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `name` varchar(255) NOT NULL,
  `content_type_id` int(11) NOT NULL,
  `codename` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=49 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.cartelera_asiento
CREATE TABLE IF NOT EXISTS `cartelera_asiento` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `sala_id` int(11) NOT NULL,
  `fila` char(1) NOT NULL,
  `numero` int(11) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `sala_id` (`sala_id`,`fila`,`numero`),
  CONSTRAINT `FK_cartelera_asiento_cartelera_sala` FOREIGN KEY (`sala_id`) REFERENCES `cartelera_sala` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=217 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.cartelera_funcion
CREATE TABLE IF NOT EXISTS `cartelera_funcion` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `pelicula_id` int(11) NOT NULL,
  `fecha_hora` datetime NOT NULL,
  `sala_id` int(11) NOT NULL,
  `precio` decimal(8,2) NOT NULL,
  `idioma` varchar(15) NOT NULL,
  `activa` tinyint(4) NOT NULL DEFAULT 1,
  PRIMARY KEY (`id`),
  KEY `FK_cartelera_funcion_cartelera_pelicula` (`pelicula_id`),
  KEY `FK_cartelera_funcion_cartelera_sala` (`sala_id`),
  CONSTRAINT `FK_cartelera_funcion_cartelera_pelicula` FOREIGN KEY (`pelicula_id`) REFERENCES `cartelera_pelicula` (`id`) ON UPDATE NO ACTION,
  CONSTRAINT `FK_cartelera_funcion_cartelera_sala` FOREIGN KEY (`sala_id`) REFERENCES `cartelera_sala` (`id`) ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.cartelera_pelicula
CREATE TABLE IF NOT EXISTS `cartelera_pelicula` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `titulo` varchar(150) NOT NULL,
  `sinopsis` text DEFAULT NULL,
  `genero` varchar(50) DEFAULT NULL,
  `clasificacion` varchar(10) DEFAULT NULL,
  `duracion_min` int(11) NOT NULL,
  `poster` varchar(255) DEFAULT NULL,
  `activa` tinyint(4) NOT NULL DEFAULT 1,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.cartelera_sala
CREATE TABLE IF NOT EXISTS `cartelera_sala` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `nombre` varchar(50) NOT NULL,
  `filas` int(11) NOT NULL,
  `asientos_por_fila` int(11) NOT NULL,
  `tipo` varchar(5) NOT NULL DEFAULT '2D',
  `activa` tinyint(4) NOT NULL DEFAULT 1,
  PRIMARY KEY (`id`),
  UNIQUE KEY `nombre` (`nombre`)
) ENGINE=InnoDB AUTO_INCREMENT=5 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.django_content_type
CREATE TABLE IF NOT EXISTS `django_content_type` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) NOT NULL,
  `model` varchar(100) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.django_migrations
CREATE TABLE IF NOT EXISTS `django_migrations` (
  `id` bigint(20) NOT NULL AUTO_INCREMENT,
  `app` varchar(255) NOT NULL,
  `name` varchar(255) NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=19 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.django_session
CREATE TABLE IF NOT EXISTS `django_session` (
  `session_key` varchar(40) NOT NULL,
  `session_data` longtext NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.reservaciones_boleto
CREATE TABLE IF NOT EXISTS `reservaciones_boleto` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `reservacion_id` int(11) NOT NULL,
  `funcion_id` int(11) NOT NULL,
  `asiento_id` int(11) NOT NULL,
  `precio` decimal(8,2) NOT NULL,
  `codigo` varchar(20) NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `codigo` (`codigo`),
  UNIQUE KEY `Boleto_unico` (`funcion_id`,`asiento_id`),
  KEY `FK_reservaciones_boleto_cartelera_asiento` (`asiento_id`),
  KEY `FK_reservaciones_boleto_reservaciones_reservacion` (`reservacion_id`),
  CONSTRAINT `FK_reservaciones_boleto_cartelera_asiento` FOREIGN KEY (`asiento_id`) REFERENCES `cartelera_asiento` (`id`) ON UPDATE NO ACTION,
  CONSTRAINT `FK_reservaciones_boleto_cartelera_funcion` FOREIGN KEY (`funcion_id`) REFERENCES `cartelera_funcion` (`id`) ON UPDATE NO ACTION,
  CONSTRAINT `FK_reservaciones_boleto_reservaciones_reservacion` FOREIGN KEY (`reservacion_id`) REFERENCES `reservaciones_reservacion` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION,
  CONSTRAINT `precio_positivo` CHECK (`precio` > 0)
) ENGINE=InnoDB AUTO_INCREMENT=13 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.reservaciones_cancelacion
CREATE TABLE IF NOT EXISTS `reservaciones_cancelacion` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `reservacion_id` int(11) NOT NULL,
  `motivo` varchar(255) NOT NULL,
  `estado` varchar(20) NOT NULL DEFAULT 'pendiente',
  `respuesta` varchar(255) DEFAULT NULL,
  `fecha` datetime NOT NULL,
  `fecha_respuesta` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `reservacion_id` (`reservacion_id`),
  CONSTRAINT `FK_reservaciones_cancelacion_reservaciones_reservacion` FOREIGN KEY (`reservacion_id`) REFERENCES `reservaciones_reservacion` (`id`) ON DELETE CASCADE ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.reservaciones_reservacion
CREATE TABLE IF NOT EXISTS `reservaciones_reservacion` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `usuario_id` int(11) NOT NULL,
  `empleado_id` int(11) DEFAULT NULL,
  `funcion_id` int(11) NOT NULL,
  `metodo_pago` varchar(10) NOT NULL,
  `tarjeta_marca` varchar(20) DEFAULT NULL,
  `tarjeta_final` char(4) DEFAULT NULL,
  `estado` varchar(20) NOT NULL DEFAULT 'pendiente',
  `total` decimal(8,2) NOT NULL,
  `fecha` datetime NOT NULL DEFAULT current_timestamp(),
  PRIMARY KEY (`id`),
  KEY `FK_cartelera_asiento_usuarios_usuario` (`usuario_id`),
  KEY `FK_cartelera_asiento_usuarios_usuario_2` (`empleado_id`),
  KEY `FK_cartelera_asiento_cartelera_funcion` (`funcion_id`),
  CONSTRAINT `FK_cartelera_asiento_cartelera_funcion` FOREIGN KEY (`funcion_id`) REFERENCES `cartelera_funcion` (`id`) ON UPDATE NO ACTION,
  CONSTRAINT `FK_cartelera_asiento_usuarios_usuario` FOREIGN KEY (`usuario_id`) REFERENCES `usuarios_usuario` (`id`) ON UPDATE NO ACTION,
  CONSTRAINT `FK_cartelera_asiento_usuarios_usuario_2` FOREIGN KEY (`empleado_id`) REFERENCES `usuarios_usuario` (`id`) ON UPDATE NO ACTION
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

-- Volcando estructura para tabla cine.usuarios_usuario
CREATE TABLE IF NOT EXISTS `usuarios_usuario` (
  `id` int(11) NOT NULL AUTO_INCREMENT,
  `username` varchar(150) NOT NULL,
  `password` varchar(128) NOT NULL,
  `email` varchar(254) NOT NULL,
  `first_name` varchar(150) NOT NULL,
  `last_name` varchar(150) NOT NULL,
  `rol` varchar(20) NOT NULL DEFAULT 'cliente',
  `telefono` varchar(15) DEFAULT NULL,
  `is_staff` tinyint(4) NOT NULL DEFAULT 0,
  `is_active` tinyint(4) NOT NULL DEFAULT 1,
  `date_joined` datetime NOT NULL DEFAULT current_timestamp(),
  `last_login` datetime DEFAULT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;

-- La exportación de datos fue deseleccionada.

/*!40103 SET TIME_ZONE=IFNULL(@OLD_TIME_ZONE, 'system') */;
/*!40101 SET SQL_MODE=IFNULL(@OLD_SQL_MODE, '') */;
/*!40014 SET FOREIGN_KEY_CHECKS=IFNULL(@OLD_FOREIGN_KEY_CHECKS, 1) */;
/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40111 SET SQL_NOTES=IFNULL(@OLD_SQL_NOTES, 1) */;
