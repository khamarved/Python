
document.addEventListener('DOMContentLoaded', function () {

    const csrfToken = document.querySelector(
        '[name=csrfmiddlewaretoken]'
    ).value;

    const messageBox = document.getElementById('msg');

    document.querySelectorAll('.save-beds').forEach(function (button) {

        button.addEventListener('click', async function () {

            const pk = button.dataset.pk;

            const input = document.getElementById(`beds-input-${pk}`);
            const bedsCell = document.getElementById(`beds-${pk}`);

            const availableBeds = input.value === ''
                ? null
                : Number(input.value);

            try {

                const response = await fetch(`/pgs/${pk}/beds/`, {
                    method: 'POST',

                    headers: {
                        'Content-Type': 'application/json',
                        'X-CSRFToken': csrfToken
                    },

                    body: JSON.stringify({
                        available_beds: availableBeds
                    })
                });

                const data = await response.json();

                if (!response.ok) {
                    throw new Error(
                        data.error || 'Unable to update beds.'
                    );
                }

                bedsCell.textContent = data.available_beds;

                messageBox.textContent =
                    `Beds updated for ${data.name}`;

                messageBox.style.color = 'green';

            } catch (error) {

                messageBox.textContent = error.message;
                messageBox.style.color = 'red';

            }

            messageBox.style.display = 'block';
            messageBox.scrollIntoView({
            behavior: 'smooth',
            block: 'center'
            });

            setTimeout(function () {
                messageBox.style.display = 'none';
            }, 3000);

        });

    });

});
