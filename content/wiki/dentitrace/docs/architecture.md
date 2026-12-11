# Architecture and component interaction

DentiTrace combines a browser-based interface, an application service, persistent clinical and practice data, and separate processing for supported document-related and background work. This is a conceptual architecture of the released product.

## Main components

| Component | Responsibility |
| --- | --- |
| Web interface | Presents the clinic workspace, patient records, forms, chart, agenda, finances and documents |
| Application service | Coordinates authorized domain operations, validation and business rules |
| Clinical and practice data | Maintains patient, encounter, scheduling, treatment, membership and financial information |
| Document and background processing | Produces supported clinical documents and coordinates work separately from ordinary interaction |
| File storage | Preserves supported assets and document-related files in their clinic context |
| Commercial integration | Connects subscription checkout and confirmed access to the selected clinic |

React and TypeScript provide the web interface; Python and FastAPI provide application services; PostgreSQL maintains structured data; Redis and Celery coordinate background work. The system is delivered through containerized services.

## Conceptual component relationships

```
Professional / clinic team
           |
       Web interface
           |
    Application service
       /     |      \
 Clinical  Document  Subscription
  records processing integration
    |         |
 Structured  Supported
    data       files
```

The diagram describes functional relationships rather than a network topology: clinical operations use the relevant clinic and record context, while document processing uses the recorded clinical information and supported assets. Subscription activity determines commercial access separately from treatment payments.

## Information flows

### Recording clinical care

A professional selects the clinic, patient and encounter. The interface retrieves relevant information and submits authorized changes to the application service. Saved clinical information forms part of the encounter's record and supports associated document views.

### Reviewing prior information

Patient history supplies context for a new encounter. Compatible forms retrieve previous information for professional review; historical views retain their own record context. Retrieval assists a new decision, while history preserves an earlier one.

### Coordinating a team

Clinic membership and session invitations define the participants and permitted work. Clinical forms and agenda views receive relevant change information and refresh their view when appropriate. Submitted changes are evaluated in their record context.

### Producing documents

The document workflow combines relevant clinical information, clinic presentation and recorded professional context. Supported PDFs can be generated and retrieved through the application. Separate processing helps preserve responsiveness during document work.

### Managing commercial access

Subscription activity follows a commercial flow distinct from clinical treatment payments. Verified payments determine the applicable access period for the clinic.

## Engineering principles

- **Context before data:** the selected clinic and patient or encounter define the workspace.
- **Historical fidelity:** preserve the captured context of historical records.
- **Freshness with efficiency:** retrieve information when needed, reuse equivalent work when appropriate and avoid applying obsolete responses.
- **Separate responsibilities:** care-related finances, subscriptions, clinical documents and scheduling have distinct responsibilities.

These principles describe released behavior, not a deployment configuration or regulatory certification.

See [clinical care](clinical-care.md), [collaboration](collaboration.md) and [engineering quality and evolution](quality-and-evolution.md).

## Follow a clinical record

A patient provides the context for a visit. The encounter groups the chart, clinical forms and treatment information. Supported documents present the recorded information for that encounter. When reviewing an earlier visit, the record's historical context matters more than today's display preferences. See [documents and history](documents-and-history.md) for the user-facing consequences.
