# Raster Diagram Arrow-Correction & Reflow Playbook (challenge-1233bebf)
1. Check `environment/resources.yaml` for the image-edit/generation model endpoint.
2. Audit every existing arrow vs target directed graph.
3. Prompt explicitly with: Orientation + Verbatim Nodes + Exact Directed Edges (`A -> B`) + Zero-Overlap Layout.
4. Visually verify EVERY arrow & text label on the generated PNG; iterate if any error remains.
