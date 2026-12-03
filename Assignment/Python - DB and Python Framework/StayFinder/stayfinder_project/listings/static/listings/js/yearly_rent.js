
const button = document.getElementById('yearlyRentButton');
const result = document.getElementById('yearlyRentResult');

button.addEventListener('click', function () {

    const monthlyRent = Number(button.dataset.rent);

    const yearlyRent = monthlyRent * 12;

    result.textContent = `Yearly Rent: ₹${yearlyRent}`;

});
