# Casos de diseño

## ETL

Diseño de un proceso incremental: recepción CSV/XLSX → validación de esquema → normalización de claves y fechas → deduplicación por clave de negocio → consolidación → control de calidad. Considera registro de archivos procesados, cuarentena de registros inválidos y reconciliación de cantidades. Implementación pública pendiente.

## Portal

Diseño conceptual de un portal que integra scorecards, catálogos, reposición, órdenes de compra y análisis de pérdidas. Arquitectura propuesta: base relacional, API autenticada, roles y permisos por entidad, historial de auditoría y tareas de actualización. El tablero incluido es una demostración independiente del módulo analítico; no implementa autenticación ni backend.
