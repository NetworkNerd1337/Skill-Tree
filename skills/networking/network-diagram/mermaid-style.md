# Mermaid Style Template

Use this style for every network diagram the network-diagram skill
draws. Copy the block, fill in the nodes and links, keep the
class definitions as they are.

## The style

- Direction: top to bottom (`flowchart TD`), unless the user asks
  for left to right (`flowchart LR`).
- Node ids: short, lowercase, letters and digits only.
- Node labels: the device name, in quotes.
- Link labels: in quotes, on the link. Interface names, or the
  purpose of the link, or both.
- Colors: dark fill `#1A1A1A`, text `#E5E5E5`. Core devices get a
  green border `#4ADE80`. Edge devices get a blue border
  `#38BDF8`. Hosts get a bronze border `#C9A86A`.

## Template

```mermaid
flowchart TD
    classDef core fill:#1A1A1A,stroke:#4ADE80,stroke-width:2px,color:#E5E5E5
    classDef edge fill:#1A1A1A,stroke:#38BDF8,stroke-width:2px,color:#E5E5E5
    classDef host fill:#1A1A1A,stroke:#C9A86A,stroke-width:2px,color:#E5E5E5

    r1["r1"]:::core
    r2["r2"]:::core
    h1["h1"]:::host

    r1 -- "link, interfaces or purpose" --- r2
    r1 -- "link, interfaces or purpose" --- h1
```

## Rules

- One node per device. A device never appears twice.
- A link never appears without a label.
- If a link is the same on both ends, label it once, on the link.
- Keep the diagram flat. No subgraphs unless the user asks for
  them, and no more than one level deep when they do.
