def get_set_input(set_name):
    """Function to get set input from the user."""
    # Prompt user for set elements
    print(f"Enter the elements of Set {set_name}:")
    elements = input().split(',')
    
    # Convert the input strings to integers and eliminate duplicates
    set_elements = []
    for element in elements:
        try:
            element = int(element.strip())  # Remove spaces and convert to integer
            if element not in set_elements:  # Avoid duplicates in the set
                set_elements.append(element)
        except ValueError:
            print(f"Invalid input: '{element.strip()}' is not an integer. Skipping.")
    
    return set_elements

def union(set_a, set_b):
    """Return the union of two sets (A U B)."""
    result = set_a.copy()
    for element in set_b:
        if element not in result:
            result.append(element)
    return result

def intersection(set_a, set_b):
    """Return the intersection of two sets (A ∩ B)."""
    result = []
    for element in set_a:
        if element in set_b:
            result.append(element)
    return result

def difference(set_a, set_b):
    """Return the difference of two sets (A - B)."""
    result = []
    for element in set_a:
        if element not in set_b:
            result.append(element)
    return result

def get_set_input(set_name):
    """Function to get input from the user for a set."""
    # Prompt the user to enter the set elements
    print(f"Enter the elements of Set {set_name} (separated by spaces):")
    elements = input().split()

    # Convert the elements to integers and eliminate duplicates
    set_elements = []
    for element in elements:
        try:
            num = int(element)
            if num not in set_elements:  # Avoid duplicates
                set_elements.append(num)
        except ValueError:
            print(f"Invalid input '{element}' ignored. Please enter only integers.")

    return set_elements


def display_set_results(set_name, set_elements):
    """Display the set in the requested format."""
    print(f"Set {set_name}: {{{', '.join(map(str, sorted(set_elements)))} }}")


def main():
    # Get sets from user input
    set_a = get_set_input("A")
    set_b = get_set_input("B")

    # Display the original sets
    display_set_results("A", set_a)
    display_set_results("B", set_b)

    # Perform set operations
    union_result = union(set_a, set_b)
    intersection_result = intersection(set_a, set_b)
    difference_result = difference(set_a, set_b)

    # Display the results
    display_set_results("Union (A U B)", union_result)
    display_set_results("Intersection (A ∩ B)", intersection_result)
    display_set_results("Difference (A - B)", difference_result)

if __name__ == "__main__":
    main()
