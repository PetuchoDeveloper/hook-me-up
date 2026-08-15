# Hook Me Up

A webhook delivery service built as a small showoff of full stack engineering

## Objective

Demonstrate a deep understanding of the technologies used, as well as:

HTTP semantics
Authentication and Authorization
DB transactions
Concurrency
Background workers
Retry scheduling
Idempotency
Failure recovery
HMAC signatures
API design
Testing and QA
logging and observability


Hook Me Up is not commercial webhook platform. so it has the Unlicense. use it as you please

## Scope
Core entities

The application contains the following primary domain concepts:

User
Project
APIKey
Destination
Event
Delivery
DeliveryAttempt

Related as the following:

User
  │
  └── Project
        ├── API Keys
        ├── Destinations
        └── Events
              │
              └── Deliveries
                    │
                    └── Delivery Attempts

A project is linked to a tenant. and all the projects' objects are linked exactly to that one project.

## Expected User Flow

User signs up
Creates a project
Generates an API key
Registers a webhook destination
An external app submits an event using the API key
HMU registers the event
HMU creates a delivery work
HMU worker claims the job
HMU signs the webhook payload
HMU sends it to the destination
Records the result
=> if an job fails it retries until it is marked dead/delivered
User can check delivery status from a dashboard
User can manually request a retry

## Delivery Guarantees

HMU Promises at-least-once delivery, not exactly-once. but it carries an identifier so receivers can use it for deduplication
The system remains consistent after: duplicate/parallel request, HTTP/network/process failures, App restarts and delayed job retries

## Explicit Non-Goals

The following features are intentionally left out of this personal project:

billing
subscriptions
payment processing
organization hierarchies
invitation systems
OAuth providers
social login
GraphQL
WebSockets
Kafka
Kubernetes
microservices
mobile applications
AI features
workflow builders
custom scripting
configurable retry policies per customer
email notifications
SMS notifications
advanced RBAC
enterprise SSO
multiple regions
multi-cloud deployment
analytics dashboards
custom domains
plugin systems