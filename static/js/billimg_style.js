const medicineData = {
            "Paracetamol": { strength: "500 mg", price: 20, stock: 100 },
            "Ibuprofen": { strength: "400 mg", price: 30, stock: 80 },
            "Amoxicillin": { strength: "250 mg", price: 50, stock: 50 },
            "Ciprofloxacin": { strength: "500 mg", price: 60, stock: 40 },
            "Metformin": { strength: "850 mg", price: 45, stock: 70 },
            "Cetirizine": { strength: "10 mg", price: 25, stock: 90 },
            "Azithromycin": { strength: "500 mg", price: 100, stock: 35 },
            "Omeprazole": { strength: "20 mg", price: 55, stock: 60 }
        };

        let grandTotal = 0;

        function updateFields() {
            const med = document.getElementById("medicine").value;
            const data = medicineData[med];
            document.getElementById("strength").value = data.strength;
            document.getElementById("stock").value = data.stock;
            document.getElementById("quantity").max = data.stock;
            document.getElementById("quantity").value = 1;
        }

        function addToBill() {
            const billNo = document.getElementById("billNo").value.trim();
            const customerName = document.getElementById("customerName").value.trim();
            const med = document.getElementById("medicine").value;
            const quantity = parseInt(document.getElementById("quantity").value, 10);
            const data = medicineData[med];

            if (!billNo || !customerName) {
                alert("Please enter both Bill No and Customer Name.");
                return;
            }

            if (quantity > data.stock) {
                alert(`Only ${data.stock} units of ${med} available.`);
                return;
            }

            // Show details
            document.getElementById("displayBillNo").innerText = billNo;
            document.getElementById("displayCustomerName").innerText = customerName;

            // Add item to bill
            const totalPrice = quantity * data.price;
            const row = document.createElement("tr");
            row.innerHTML = `
                <td>${med}</td>
                <td>${data.strength}</td>
                <td>${quantity}</td>
                <td>${data.price.toFixed(2)}</td>
                <td>${totalPrice.toFixed(2)}</td>
            `;
            document.querySelector("#billTable tbody").appendChild(row);

            // Update grand total
            grandTotal += totalPrice;
            document.getElementById("grandTotal").innerText = `Grand Total: Rs ${grandTotal.toFixed(2)}`;

            // Update stock
            data.stock -= quantity;
            updateFields();
        }

        function clearBill() {
            document.querySelector("#billTable tbody").innerHTML = "";
            document.getElementById("grandTotal").innerText = "Grand Total: Rs 0";
            document.getElementById("displayBillNo").innerText = "";
            document.getElementById("displayCustomerName").innerText = "";
            grandTotal = 0;
            updateFields();
        }

        function setCurrentDate() {
            const today = new Date();
            const formatted = today.toLocaleDateString();
            document.getElementById("displayDate").innerText = formatted;
        }

        window.onload = () => {
            updateFields();
            setCurrentDate();
        };