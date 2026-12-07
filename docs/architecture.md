# Q2 - Architecture technique

Auteur : Mustapha Aarab, Master SDIA, ENSET, UH2C.

```mermaid
flowchart TB
    U[Client Web / mobile] --> UI[React + TypeScript]
    UI -->|HTTP /api| G[Gateway réactive :8888]
    G -->|lb://beneficiary-service| B[Bénéficiaires :8081]
    G -->|lb://transfer-service| T[Virements :8082]
    G -->|lb://chat-bot-service| C[Assistant :8083]
    B <-->|Commandes, événements, requêtes| A[(Axon Server :8124\nBroker + Event Store)]
    T <-->|Commandes, événements, requêtes| A
    B --> BP[(H2 projection bénéficiaires)]
    T --> TP[(H2 projection virements)]
    C -->|MCP SSE, outils de lecture| B
    C -->|MCP SSE, outils de lecture| T
    C -->|HTTPS, appels d'outils| L[Google Gemini]
    E[Eureka :8761] -.-> G
    E -.-> B
    E -.-> T
    E -.-> C
    F[Config Server natif :9999] -.-> G
    F -.-> B
    F -.-> T
    F -.-> C
    F -.-> E
    R[config-repo/] --> F
```

Les agrégats valident les commandes puis publient leurs événements dans Axon Server. Leur état est reconstruit depuis ces événements. Les projections H2 sont alimentées par des processeurs d'événements et servent les requêtes Axon. Un HTTP 202 signifie que la commande a été acceptée ; le frontend attend ensuite la projection, car la lecture est éventuellement cohérente.

Les services n'échangent pas d'événements métier par HTTP. Le service de virements vérifie l'existence du bénéficiaire par le QueryGateway Axon. MCP utilise son propre transport HTTP/SSE pour les lectures de l'assistant, comme le prévoit le sujet. Aucun outil MCP de création ou de changement d'état n'est exposé.

Un identifiant de bénéficiaire est dérivé du RIB normalisé. La contrainte d'unicité du flux d'événements Axon constitue la protection définitive contre deux créations concurrentes du même RIB ; une recherche dans la projection ne suffirait pas.

Pour le POC, chaque source dispose d'un solde simulé déterministe. Ce contrôle ne constitue pas un grand livre bancaire : aucune réservation ni écriture de débit n'est effectuée. Une version réelle demanderait un agrégat de compte, une réservation et une saga de compensation.
