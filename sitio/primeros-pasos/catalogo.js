window.TRAINING_ROLES = [
  { key: 'cuenta', label: 'Quien crea la cuenta' },
  { key: 'administracion', label: 'Administración' },
  { key: 'odontologia', label: 'Odontología' }
];

window.TRAINING_VIDEOS = [
  {
    number: 1,
    title: 'Crear tu cuenta',
    audience: ['cuenta'],
    audienceLabel: 'Quien crea la cuenta',
    minutes: 2,
    requires: [],
    status: 'disponible',
    file: '01-crear-tu-cuenta.mp4',
    subtitles: '01-crear-tu-cuenta.vtt',
    summary: 'Registra tu empresa, confirma tu correo, crea tu contraseña y entra por primera vez.',
    covers: ['Comenzar desde la página de Holos', 'Datos de la empresa y del administrador', 'Confirmar el correo y crear la contraseña', 'Primer inicio de sesión']
  },
  {
    number: 2,
    title: 'Probar la demo de un día',
    audience: ['cuenta'],
    audienceLabel: 'Quien quiere explorar antes de registrarse',
    minutes: 2,
    requires: [],
    status: 'disponible',
    file: '02-probar-la-demo-de-un-dia.mp4',
    subtitles: '02-probar-la-demo-de-un-dia.vtt',
    summary: 'Explora Holos durante 24 horas con datos de ejemplo, sin tarjeta y sin crear tu cuenta.',
    covers: ['Elegir el tipo de negocio', 'Pedir la demo y confirmar el correo', 'Entrar con la clave de un solo uso', 'Recorrer ventas e inventario de ejemplo']
  },
  {
    number: 3,
    title: 'Configurar tu empresa',
    audience: ['administracion'],
    audienceLabel: 'Administración',
    minutes: 3,
    requires: [1],
    status: 'disponible',
    file: '03-configurar-tu-empresa.mp4',
    subtitles: '03-configurar-tu-empresa.vtt',
    summary: 'Deja lista la compañía, su giro de negocio y el año fiscal, y empieza a sumar a tu equipo.',
    covers: ['Datos fiscales de la compañía', 'Perfil del negocio y giro', 'Abrir el año fiscal antes de facturar', 'Alta de un usuario con rol y compañía']
  },
  {
    number: 4,
    title: 'Odontología: pacientes, citas y odontograma',
    audience: ['odontologia'],
    audienceLabel: 'Consultorio odontológico',
    minutes: 3,
    requires: [1, 3],
    status: 'disponible',
    file: '04-odontologia-pacientes-citas-y-odontograma.mp4',
    subtitles: '04-odontologia-pacientes-citas-y-odontograma.vtt',
    summary: 'Registra al paciente, agenda su cita y marca el estado de cada pieza en el odontograma. Parte de una compañía con el giro Odontología activo.',
    covers: ['Ficha del paciente y búsqueda', 'Cita con especialidad, fecha y motivo', 'Odontograma por pieza con estado y nota']
  },
  {
    number: 5,
    title: 'Odontología: plan de tratamiento y cobro',
    audience: ['odontologia'],
    audienceLabel: 'Consultorio odontológico',
    minutes: 3,
    requires: [3, 4],
    status: 'disponible',
    file: '05-odontologia-plan-de-tratamiento-y-cobro.mp4',
    subtitles: '05-odontologia-plan-de-tratamiento-y-cobro.vtt',
    summary: 'Planifica el tratamiento, apruébalo, factura lo que se hizo y registra el pago. Parte de los servicios del consultorio cargados en Inventario y una bodega creada.',
    covers: ['Vincular al paciente como cliente de ventas', 'Plan con procedimientos, piezas y precios', 'Aprobar, completar y facturar', 'Registrar el pago de la factura']
  }
];

window.TRAINING_LEGACY = [];
