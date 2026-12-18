# Changelog

Este archivo registra los cambios propios de [Geek-MD/watchtower](https://github.com/Geek-MD/watchtower).
El fork está en desarrollo. Las secciones marcadas como «En desarrollo» todavía
no anuncian una publicación. Los cambios anteriores a v1.7.2 se consultan en el
[proyecto original](https://github.com/containrrr/watchtower/releases).

Las versiones siguen `MAJOR.MINOR.PATCH`. Usa `Added`, `Changed`, `Fixed` y `Removed`
para preparar las notas de cada release. El workflow utiliza exactamente la sección
que coincide con el tag y con `VERSION`.

## [Unreleased]

## [1.7.3] - En desarrollo

### Added

- Instrucciones completas para clonar el fork, construir y actualizar una imagen local.
- Este changelog y extracción de notas de release con validación de versión.
- Borradores de prerelease en GitHub con binarios y notas tomadas del changelog.
- Validación de la construcción local de Docker en CI.

### Changed

- README dedicado al fork de Geek-MD, su origen, su estado de desarrollo y su uso personal.
- Versión de desarrollo actualizada a v1.7.3.
- Los archivos de binarios de release incluyen README, changelog, licencia y VERSION.
- Publicación de documentación únicamente mediante ejecución manual.

### Fixed

- Fallo de CI por usuario y contraseña de registro vacíos al intentar publicar imágenes.
- Configuración de releases heredada que apuntaba a los registros de containrrr.

### Removed

- Publicación automática en Docker Hub y GHCR desde los workflows de desarrollo y releases.
- Dependencia de secretos de registros externos para compilar o preparar un release.

## [1.7.2] - Base inicial del fork

### Added

- Negociación automática de la API de Docker, conservando los overrides explícitos.
- Pruebas de negociación con daemons antiguos, Docker 29 y versiones posteriores.
- Matriz de integración con Docker 24, 28 y 29 para comprobar el reemplazo de contenedores.
- Archivo VERSION para las compilaciones locales.

### Changed

- SDK y CLI de Docker actualizados de 24.0.7 a 28.5.2.
- Go mínimo actualizado a 1.24 y workflows adaptados.
- Tipos y llamadas adaptados al SDK nuevo y al formato de configuración de imágenes.
- El Dockerfile autocontenido construye el checkout del fork en lugar de clonar upstream.

### Fixed

- API 1.25 fija que impedía conectar con Docker 29.
- Envío del campo MAC por red a daemons con API anterior a 1.44.
- Pérdida de la referencia a la imagen anterior en la prueba de actualización con Docker 29.

### Removed

- Triggers `pull_request_target` restringidos en repositorios públicos.
- Aprobación automática de Dependabot y saludos automáticos en PRs heredados de upstream.
