import math

def calculate_circumference(radius):
    """
    Calculate the circumference of a circle given its radius.
    
    Args:
        radius (float): The radius of the circle
        
    Returns:
        float: The circumference of the circle
    """
    return 2 * math.pi * radius



if __name__ == "__main__":
    radius = float(input("Enter the radius of the circle: "))
    circumference = calculate_circumference(radius)
    print(f"Circumference: {circumference:.2f}")
