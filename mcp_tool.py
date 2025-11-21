await asyncio.gather(
                    *[
                        mcp_service.get_as_langchain_tool(
                            t.get("mcp_id"), t.get("name")
                        )
                        for t in mcp_primitives
                        if t.get("type") == 1
                    ]
                )
