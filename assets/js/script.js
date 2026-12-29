// script.js - Funcionalidades mínimas para sitio legal
// Optimizado para GitHub Pages - Versión free/open source

document.addEventListener('DOMContentLoaded', function() {
  // Formulario contacto - validación básica
  const forms = document.querySelectorAll('form');
  
  forms.forEach(form => {
    form.addEventListener('submit', function(e) {
      // Validación simple
      const inputs = form.querySelectorAll('input[required], textarea[required]');
      let valid = true;
      
      inputs.forEach(input => {
        if (!input.value.trim()) {
          valid = false;
          input.style.borderColor = '#e53e3e';
        } else {
          input.style.borderColor = '';
        }
      });
      
      if (!valid) {
        e.preventDefault();
        alert('Por favor completa todos los campos obligatorios marcados.');
      }
    });
  });
  
  // Smooth scroll para enlaces internos
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });
});