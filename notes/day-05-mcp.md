# Day 5: MCP Architecture

MCP is the standard protocol for connecting AI agents to tools.
Built by Anthropic, now governed by Linux Foundation.
Uses JSON-RPC 2.0 over stdio or Streamable HTTP transport.

Three primitives: tools, resources, prompts.
Tools are executable. Resources are read-only data. Prompts are templates.
