#!/usr/bin/env python3
import argparse
import os
import sys
from pathlib import Path
from nexus_knowledge_mcp import _chunk_and_embed, knowledge_db, embed_model, WORKSPACE_DIR, incremental_scan
import zvec

def cmd_scan(args):
    """Recursively scan project files and ingest them into Zvec (Incremental)."""
    if not knowledge_db:
        print("[Error] Zvec DB unavailable.")
        return
    
    target_dir = Path(WORKSPACE_DIR) / args.path
    if not target_dir.exists():
        print(f"[Error] Directory not found: {args.path}")
        return

    # Use the shared logic from nexus_knowledge_mcp
    result = incremental_scan(target_dir)
    print(result)

def cmd_search(args):
    """Search Zvec knowledge base for relevant information."""
    if not knowledge_db:
        print("[Error] Zvec DB unavailable.")
        return
        
    print(f"\nSearching for: '{args.query}'")
    if args.path or args.entity:
        print(f" - Path Filter: {args.path}")
        print(f" - Entity Filter: {args.entity}")
    
    # Build Zvec filter string
    filters = []
    if args.path:
        filters.append(f'source_path LIKE "%{args.path}%"')
    if args.entity:
        filters.append(f'entity_names LIKE "%{args.entity}%"')
        
    filter_str = " AND ".join(filters) if filters else None
    
    query_vec = embed_model.embed(args.query)
    results = knowledge_db.query(
        vectors=zvec.VectorQuery(field_name="dense_embedding", vector=query_vec),
        topk=args.limit,
        filter=filter_str,
        output_fields=["content", "source_path", "entity_names"]
    )
    
    if not results:
        print("No results found.")
        return
        
    for i, doc in enumerate(results):
        print(f"\n--- Result [{i+1}] ---")
        print(f"Source: {doc.fields.get('source_path')}")
        entities = doc.fields.get('entity_names')
        if entities:
            print(f"Entities: {entities}")
        content = doc.fields.get('content','').strip()
        print(f"Content Preview:\n{content[:500]}...")

def main():
    parser = argparse.ArgumentParser(description="NEXUS Knowledge Base Manager")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Command: scan
    scan_parser = subparsers.add_parser("scan", help="Scan project directory and update index")
    scan_parser.add_argument("path", nargs="?", default=".", help="Root path to scan (default: .)")

    # Command: search
    search_parser = subparsers.add_parser("search", help="Search the knowledge base")
    search_parser.add_argument("query", help="Search query string")
    search_parser.add_argument("--limit", type=int, default=5, help="Max number of results (default: 5)")
    search_parser.add_argument("--path", help="Filter by source path (substring match)")
    search_parser.add_argument("--entity", help="Filter by entity name (class/function)")

    args = parser.parse_args()

    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "search":
        cmd_search(args)
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
