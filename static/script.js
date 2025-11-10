// =================================================================
// DYNAMIC ORDER FORM: Add Another Item Functionality
// =================================================================

// Get a reference to the "Add Item" button and the container for the dropdowns
const addItemBtn = document.getElementById('add-item-btn');
const itemsContainer = document.getElementById('items-container');

// Store the HTML for a single item dropdown menu to easily clone it
const itemDropdownHTML = `
    <label>Select Item</label>
    <select name="items[]" required>
        <option value="">-- Select an item --</option>
        <optgroup label="Hot Coffee">
            <option value="espresso">Espresso - ₹49</option>
            <option value="macchiato">Macchiato - ₹59</option>
            <option value="americano">Americano - ₹59</option>
            <option value="cortado">Cortado - ₹59</option>
            <option value="latte">Cafe Latte - ₹79</option>
            <option value="cappuccino">Cappuccino - ₹78</option>
            <option value="mocha">Cafe Mocha - ₹89</option>
            <option value="flat-white">Flat White - ₹89</option>
            <option value="irish-hot">Irish Coffee - ₹99</option>
        </optgroup>
        <optgroup label="Brew Coffee">
            <option value="brew-classic">Classic Brew - ₹79</option>
            <option value="brew-flavor">Flavored Brew - ₹99</option>
            <option value="cold-brew-classic">Classic Cold Brew - ₹79</option>
            <option value="cold-brew-flavor">Flavored Cold Brew - ₹99</option>
        </optgroup>
        <optgroup label="Cold Coffee">
            <option value="cold-classic">Classic - ₹119</option>
            <option value="cold-belgian">Belgian - ₹129</option>
            <option value="cold-irish">Irish - ₹139</option>
            <option value="java-chips">Java Chips - ₹149</option>
            <option value="kk-signature">KK Signature - ₹159</option>
        </optgroup>
        <optgroup label="Iced Coffee">
            <option value="iced-americano">Iced Americano - ₹69</option>
            <option value="iced-latte">Iced Latte - ₹79</option>
            <option value="vietnamese">Vietnamese Coffee - ₹129</option>
            <option value="caramel-iced">Caramel Iced Coffee - ₹109</option>
            <option value="affogato">Affogato - ₹99</option>
        </optgroup>
        <optgroup label="Pastries (₹59 each)">
            <option value="rasmalai">Rasmalai</option>
            <option value="rich-chocolate">Rich Chocolate</option>
            <option value="choco-chips">Choco Chips</option>
            <option value="red-velvet">Red Velvet</option>
            <option value="black-forest">Black Forest</option>
        </optgroup>
    </select>
`;

// Check if the add button exists on the page (i.e., if we are on index.html)
if (addItemBtn && itemsContainer) {
    // Listen for a click on the "Add Item" button
    addItemBtn.addEventListener('click', () => {
        // Create a new div element to hold the new dropdown
        const newItemDiv = document.createElement('div');
        newItemDiv.innerHTML = itemDropdownHTML;

        // Append the new div (with the new dropdown) to the container
        itemsContainer.appendChild(newItemDiv);
    });
}
