document.addEventListener('DOMContentLoaded', function () {
  const seatMap = document.getElementById('seat-map');
  if (!seatMap) return;

  const selectedInput = document.getElementById('selected-seats');
  const seats = seatMap.querySelectorAll('.seat');
  const selectedList = document.getElementById('selected-list');
  const selectedCount = document.getElementById('selected-count');
  const totalPriceEl = document.getElementById('total-price');
  const submitBtn = document.querySelector('#booking-form input[type=submit], #booking-form button[type=submit]');

  function updateSummary(){
    const selected = Array.from(seatMap.querySelectorAll('.seat.selected')).map(x => x.dataset.seat);
    selectedInput.value = selected.join(',');
    selectedList.textContent = selected.length ? selected.join(', ') : '—';
    selectedCount.textContent = selected.length;
    const total = Array.from(seatMap.querySelectorAll('.seat.selected')).reduce((acc, el) => acc + (parseInt(el.dataset.price || 150,10) || 0), 0);
    totalPriceEl.textContent = total;
    if(submitBtn){
      submitBtn.disabled = selected.length === 0;
    }
  }

  seats.forEach(s => {
    if(s.classList.contains('booked')){
      s.title = 'Booked';
      return;
    }
    s.addEventListener('click', () => {
      s.classList.toggle('selected');
      updateSummary();
    });
    s.addEventListener('mouseenter', () => s.classList.add('hover'));
    s.addEventListener('mouseleave', () => s.classList.remove('hover'));
  });

  // initial summary
  updateSummary();

});
