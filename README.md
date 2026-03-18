# port_service_tool_v2
Class Based View

# Project Summary

I built a multi-tenant service marketplace backend using Django REST Framework.

The system allows clients to raise RFQs, suppliers to submit quotations,
clients to convert them into purchase orders, and the system calculates commissions.
It also includes dispute handling and messaging between users.

The architecture is designed to be scalable, secure, and production-ready.

# Architecture

I followed a layered architecture:

- Model layer → business entities (RFQ, Quotation, PO, etc.)
- View layer → handled using ModelViewSet for clean REST structure
- Serializer layer → validation and transformation
- Core layer → reusable components like pagination, renderer, permissions

I centralized cross-cutting concerns like:
- Authentication (JWT)
- Permissions (role-based)
- Pagination
- Response formatting

# Multi-Tenant Logic

The system is multi-tenant, meaning each user only accesses their own data.

For example:
- Clients only see their RFQs and related data
- Suppliers only see their quotations
- Purchase orders are filtered based on user ownership

This is implemented using queryset filtering in ViewSets based on user roles.

# Key Features

### RFQ → Quotation → Purchase Order Flow

Client creates RFQ → Suppliers view RFQs and submit quotations → Client reviews quotations → Client creates purchase order → Commission is calculated

### Async Processing

I used Celery for asynchronous tasks.

For example:
When an RFQ is created, a background job notifies suppliers,
ensuring the API remains fast and non-blocking.

### Soft Delete

Instead of deleting records, I implemented soft delete using flags,
which helps in data recovery and auditing.

- Search + Filtering

Implemented dynamic filtering and search using query params,
allowing flexible API consumption.

### Throttling

Used custom throttling to prevent abuse of APIs like login or heavy endpoints.

# API Design

I standardized API responses using a custom renderer,
ensuring all responses follow a consistent format:

{
  success,
  message,
  data,
  pagination
}

Pagination is implemented globally using a custom pagination class.

# Authentication & Security

Used JWT authentication for stateless secure APIs.

Also implemented:
- Role-based permissions (Admin, Client, Supplier)
- Data isolation at queryset level

# Production Readiness

The system is production-ready with:

- Clean architecture
- Scalable design
- Centralized response handling
- Pagination & filtering
- Async task handling

# Challenges

One key challenge was maintaining consistent API responses
while integrating pagination and custom renderers.

I solved this by separating concerns:
- Pagination handles data structure
- Renderer handles formatting

#### Overall, the focus was on building a scalable and maintainable backend system, similar to real-world marketplace platforms.