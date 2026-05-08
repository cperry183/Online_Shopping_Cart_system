# Online_Shopping_Cart_system
For your final project, you will complete the Online Shopping Cart system. This involves refining your previous milestones and implementing the remaining functionality. Develop your code in Visual Studio Code or any other tool of your preference.

### Phase 1: Class Structures (Milestones 1 & 2 Refinement)
Ensure your two core classes are fully functional and any previous feedback has been addressed.

| Class | Required Attributes | Key Methods|
|---------|-------------------|------------|
|ItemToPurchase | name, price, quantity, description | print_item_cost() |
|ShoppingCart|customer_name, current_date, cart_items|add_item(), remove_item(), modify_item(), get_num_items(), get_cost_of_cart(), print_total(), print_descriptions()|

### Phase 2: Final Features (Steps 7–10)

Complete the implementation by adding these specific user-driven features:

- Setup: Prompt for Customer Name and Date to initialize the ShoppingCart object.
- Add Item: Capture name, description, price, and quantity to add a new object to the list.
- Remove Item: Implement logic to search the list by name and delete the corresponding item.
- Modify Quantity: Create a temporary ItemToPurchase object to pass the new quantity to the modify_item() method.

### Phase 3: The Interactive Menu (print_menu)
The program must run a continuous loop until the user selects 'q' to quit.

| Command | Action |
|---------|--------|
| a| Add an item to the cart |
|r |Remove an item from the cart|
| c| Change item quantity|
|i| Output items' descriptions|
|o| Output shopping cart (totals)|
|q| Quit|

### Submission Requirements

Submit a single Word document containing the following elements. Note: As this is the final project (worth significant points), ensure all sections are complete.

1. Pseudocode: A logical walkthrough of the entire system.
2. Source Code: The final, cleaned Python code.
3. Execution Screenshots:
   - Initializing the cart (Name/Date).
   - Adding multiple items.
   - Changing a quantity.
   - The final "Output Shopping Cart" screen showing totals.
4. Git Repository: The link to your final project repository.
