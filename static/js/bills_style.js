const medicineData = {
            "Paracetamol": { strength: "500mg", price: 20 },
            "Ibuprofen": { strength: "400mg", price: 25 },
            "Amoxicillin": { strength: "250mg", price: 30 },
            "Ciprofloxacin": { strength: "500mg", price: 35 },
            "Metformin": { strength: "500mg", price: 15 },
            "Cetirizine": { strength: "10mg", price: 10 },
            "Azithromycin": { strength: "500mg", price: 40 },
            "Omeprazole": { strength: "20mg", price: 12 }
        };

        let grandTotal = 0;

        function updateFields() {
            const selected = document.getElementById('medicine').value;
            document.getElementById('strength').value = medicineData[selected].strength;
        }

        function addToBill() {
            const medicine = document.getElementById('medicine').value;
            const quantity = parseInt(document.getElementById('quantity').value);
            const price = medicineData[medicine].price;
            const strength = medicineData[medicine].strength;
            const totalPrice = price * quantity;

            const tbody = document.querySelector('#billTable tbody');
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${medicine}</td>
                <td>${strength}</td>
                <td>${quantity}</td>
                <td>${price}</td>
                <td>${totalPrice}</td>
            `;
            tbody.appendChild(row);

            grandTotal += totalPrice;
            updateTotals();

            document.getElementById('displayCustomerName').innerText = document.getElementById('customerName').value;
            document.getElementById('displayBillNo').innerText = document.getElementById('billNo').value;
            document.getElementById('displayDate').innerText = new Date().toLocaleDateString();
        }

        function updateTotals() {
            const discount = grandTotal * 0.10;
            const finalAmount = grandTotal - discount;

            document.getElementById('grandTotalCell').innerText = `Rs ${grandTotal.toFixed(2)}`;
            document.getElementById('discountCell').innerText = `Rs ${discount.toFixed(2)}`;
            document.getElementById('finalAmountCell').innerText = `Rs ${finalAmount.toFixed(2)}`;
        }

        function clearBill() {
            document.querySelector('#billTable tbody').innerHTML = '';
            grandTotal = 0;
            updateTotals();
            document.getElementById('displayCustomerName').innerText = '';
            document.getElementById('displayBillNo').innerText = '';
            document.getElementById('displayDate').innerText = '';
        }