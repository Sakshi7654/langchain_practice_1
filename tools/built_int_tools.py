from langchain_community.tools import DuckDuckGoSearchRun, ShellTool

# duckduckgo search tool
search_tool= DuckDuckGoSearchRun()   # this is also runnable

# results=search_tool.invoke('genz')
# print(results)

# built-int shell tool
shell_tool=ShellTool()
results=shell_tool.invoke('dir')
print(results)

# 3 attributes
shell_tool.name
# .description
# .args