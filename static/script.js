
// Get the expense form
const expenseForm = document.querySelector(".expense-form form");

// Handle form submission
expenseForm.addEventListener("submit", function(event) {
    event.preventDefault();

    const inputs = expenseForm.querySelectorAll("input, select");

    const title = inputs[0].value;
    const amount = inputs[1].value;
    const category = inputs[2].value;
    const date = inputs[3].value;

    // Display entered expense
    const table = document.querySelector(".transactions tbody");

    const newRow = document.createElement("tr");

    newRow.innerHTML = `
        <td>${title}</td>
        <td>${category}</td>
        <td>${date}</td>
        <td class="amount">- ₹${Number(amount).toFixed(2)}</td>
    `;

    table.prepend(newRow);

    // Clear form
    expenseForm.reset();

    alert("Expense added successfully!");
});
