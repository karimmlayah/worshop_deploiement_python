from fastmcp import FastMCP
mcp = FastMCP(name="Calculator")

@mcp.tool()
def add(a: float, b: float) :
    """Additionne deux nombres et retourne le résultat."""
    return a + b

@mcp.tool()
def divide(a: float, b: float) :
    """Divise deux nombres et retourne le résultat.
    Gère la division par zéro."""
    if b == 0:
        return "Erreur :On peut pas diviser par zéro"
    return a / b

@mcp.tool()
def subtract(a: float, b: float) :
    """Soustrait deux nombres et retourne le résultat."""
    return a - b


@mcp.tool()
def multiply(a: float, b: float) :
    """Multiplie deux nombres et retourne le résultat."""
    return a * b

if __name__ == "__main__":
    mcp.run(transport="http")
