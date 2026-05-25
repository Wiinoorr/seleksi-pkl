<script>
  import LibraryForm from './lib/LibraryForm.svelte';
  import ReportCard from './lib/ReportCard.svelte';
  import BookList from './lib/BookList.svelte';
  import libraryBannerBg from './assets/library_banner_bg.png';
  import { onMount } from 'svelte';

  /** @type {any} */
  let reportData = $state(null);
  /** @type {any[]} */
  let historyList = $state([]);

  const defaultBooks = [
    { title: "Harry Potter dan Batu Bertuah", category: "Fiksi", available: true },
    { title: "Laskar Pelangi", category: "Fiksi", available: true },
    { title: "Bumi Manusia", category: "Fiksi", available: true },
    { title: "Dilan 1990", category: "Fiksi", available: true },
    { title: "Sapiens: Riwayat Singkat Umat Manusia", category: "Non-Fiksi", available: true },
    { title: "Atomic Habits", category: "Non-Fiksi", available: true },
    { title: "Sebuah Seni untuk Bersikap Bodo Amat", category: "Non-Fiksi", available: true },
    { title: "Kamus Besar Bahasa Indonesia", category: "Referensi", available: true },
    { title: "Ensiklopedia Sains Modern", category: "Referensi", available: true },
    { title: "Atlas Dunia Lengkap", category: "Referensi", available: true }
  ];

  let books = $state([...defaultBooks]);

  // Custom Confirmation Modal State
  let showConfirmModal = $state(false);
  /** @type {any} */
  let modalConfirmCallback = $state(null);

  /** @param {any} callback */
  function openConfirmModal(callback) {
    modalConfirmCallback = callback;
    showConfirmModal = true;
  }

  function handleModalConfirm() {
    if (modalConfirmCallback) modalConfirmCallback();
    showConfirmModal = false;
  }

  function handleModalCancel() {
    showConfirmModal = false;
  }

  /** @param {any} event */
  function handleBackdropClick(event) {
    if (event.target === event.currentTarget) {
      handleModalCancel();
    }
  }

  /** @param {any} event */
  function handleKeydown(event) {
    if (event.key === 'Escape' && showConfirmModal) {
      handleModalCancel();
    }
  }

  onMount(() => {
    // Load books
    const storedBooks = localStorage.getItem('koleksi_buku');
    if (storedBooks) {
      books = JSON.parse(storedBooks);
    } else {
      localStorage.setItem('koleksi_buku', JSON.stringify(books));
    }

    // Load history
    const stored = localStorage.getItem('riwayat_peminjaman');
    if (stored) {
      historyList = JSON.parse(stored);
      if (historyList.length > 0) {
        reportData = historyList[historyList.length - 1];
      }
    }
  });

  /** @param {any} detail */
  function handleFormSubmit(detail) {
    reportData = detail;
    const newTransaction = {
      ...detail,
      id: Date.now(),
      tanggalInput: new Date().toLocaleDateString('id-ID', {
        year: 'numeric',
        month: 'long',
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      })
    };
    historyList = [...historyList, newTransaction];
    localStorage.setItem('riwayat_peminjaman', JSON.stringify(historyList));

    // Update book availability
    const bookIndex = books.findIndex(b => b.title === detail.judulBuku);
    if (bookIndex !== -1) {
      books[bookIndex].available = false;
      books = [...books];
      localStorage.setItem('koleksi_buku', JSON.stringify(books));
    }
  }

  /** @param {any} id */
  function deleteHistory(id) {
    const transaction = historyList.find(item => item.id === id);
    if (transaction) {
      // Mark book as available again
      const bookIndex = books.findIndex(b => b.title === transaction.judulBuku);
      if (bookIndex !== -1) {
        books[bookIndex].available = true;
        books = [...books];
        localStorage.setItem('koleksi_buku', JSON.stringify(books));
      }
    }

    historyList = historyList.filter(item => item.id !== id);
    localStorage.setItem('riwayat_peminjaman', JSON.stringify(historyList));
    if (reportData && reportData.id === id) {
      reportData = historyList.length > 0 ? historyList[historyList.length - 1] : null;
    }
  }

  function clearAllHistory() {
    // TODO(security): Client-side local storage only, no database backend.
    openConfirmModal(() => {
      historyList = [];
      localStorage.removeItem('riwayat_peminjaman');
      books = defaultBooks.map(book => ({ ...book, available: true }));
      localStorage.setItem('koleksi_buku', JSON.stringify(books));
      reportData = null;
    });
  }

  /** @param {any} number */
  function formatRupiah(number) {
    return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR', minimumFractionDigits: 0 }).format(number);
  }
</script>

<nav class="navbar">
  <div class="container nav-content">
    <div class="logo">
      <span class="icon">📚</span>
      <h1>Perpustakaan Buku</h1>
    </div>
    <div class="nav-links">
      <a href="#beranda">Beranda</a>
      <a href="#koleksi">Koleksi</a>
    </div>
  </div>
</nav>

<main class="container">
  <section class="hero">
    <div class="hero-content">
      <span class="hero-badge">📚 Layanan Perpustakaan Digital</span>
      <h2>Temukan & Pinjam Buku Favorit Anda</h2>
      <p>Kelola peminjaman buku secara digital dengan praktis, cepat, dan terorganisir. Nikmati akses ke ratusan koleksi terbaik kami.</p>
      <div class="hero-actions">
        <a href="#koleksi" class="btn btn-primary-action">Lihat Koleksi</a>
        <a href="#form-peminjaman" class="btn btn-secondary-action">Pinjam Buku</a>
      </div>
      <div class="hero-stats">
        <div class="stat-item">
          <span class="stat-number">10k+</span>
          <span class="stat-label">Buku Tersedia</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">5k+</span>
          <span class="stat-label">Anggota Aktif</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">99%</span>
          <span class="stat-label">Kepuasan</span>
        </div>
      </div>
    </div>
    <div class="hero-visual">
      <div class="image-wrapper">
        <img src={libraryBannerBg} alt="Ilustrasi Perpustakaan" class="hero-image" />
        <div class="floating-card card-1">
          <span class="icon">📖</span>
          <div>
            <h4>Rekomendasi Hari Ini</h4>
            <p>Buku Best Seller</p>
          </div>
        </div>
        <div class="floating-card card-2">
          <span class="icon">⚡</span>
          <div>
            <h4>Proses Instan</h4>
            <p>Bebas Antre</p>
          </div>
        </div>
      </div>
    </div>
  </section>

  <div id="form-peminjaman" class="content-grid">
    <div class="form-section">
      <LibraryForm {books} onSubmit={handleFormSubmit} />
    </div>
    <div class="report-section">
      <ReportCard {reportData} />
    </div>
  </div>

  {#if historyList.length > 0}
    <section class="history-section card fade-in">
      <div class="history-header">
        <div>
          <h2>📋 Riwayat Peminjaman Buku</h2>
          <p class="subtitle">Daftar semua transaksi peminjaman yang tersimpan di sistem.</p>
        </div>
        <button class="btn-danger-outline" onclick={clearAllHistory}>
          🗑️ Hapus Semua
        </button>
      </div>

      <div class="table-responsive">
        <table class="history-table">
          <thead>
            <tr>
              <th>Tanggal Pinjam</th>
              <th>Nama Peminjam</th>
              <th>Status Member</th>
              <th>Judul Buku</th>
              <th>Kategori</th>
              <th>Lama Pinjam</th>
              <th>Total Denda</th>
              <th>Status Member</th>
              <th>Aksi</th>
            </tr>
          </thead>
          <tbody>
            {#each historyList as item}
              <tr>
                <td>{item.tanggalInput}</td>
                <td class="font-semibold">{item.nama}</td>
                <td>
                  <span class="badge {item.status}">{item.status.toUpperCase()}</span>
                </td>
                <td>{item.judulBuku}</td>
                <td><span class="category-tag">{item.kategori}</span></td>
                <td>
                  <div class="duration-info">
                    <span>Pinjam: Hari {item.hariPinjam}</span>
                    <span>Kembali: Hari {item.hariAktual}</span>
                    {#if item.keterlambatan > 0}
                      <span class="delay-tag">+{item.keterlambatan} hari</span>
                    {:else}
                      <span class="ontime-tag">Tepat Waktu</span>
                    {/if}
                  </div>
                </td>
                <td class="font-bold {item.totalDenda > 0 ? 'text-danger' : 'text-success'}">
                  {item.totalDenda > 0 ? formatRupiah(item.totalDenda) : 'Bebas Denda'}
                </td>
                <td>
                  <span class="member-status-tag {item.statusMember.toLowerCase()}">
                    {item.statusMember}
                  </span>
                </td>
                <td>
                  <button class="btn-icon" onclick={() => deleteHistory(item.id)} title="Hapus">
                    ❌
                  </button>
                </td>
              </tr>
            {/each}
          </tbody>
        </table>
      </div>
    </section>
  {/if}

  <section id="koleksi">
    <BookList {books} />
  </section>
</main>

<footer class="footer">
  <div class="container">
    <p>&copy; 2026 Perpustakaan Buku oleh Dewi Nur Ferlina Sugiati. All rights reserved.</p>
  </div>
</footer>

<svelte:window onkeydown={handleKeydown} />

{#if showConfirmModal}
  <div class="modal-backdrop" onclick={handleBackdropClick} onkeydown={handleKeydown} role="button" tabindex="-1">
    <div class="modal-card card">
      <div class="modal-icon">⚠️</div>
      <h3>Konfirmasi Hapus</h3>
      <p>Apakah Anda yakin ingin menghapus semua riwayat peminjaman? Tindakan ini tidak dapat dibatalkan.</p>
      <div class="modal-actions">
        <button class="btn btn-cancel" onclick={handleModalCancel}>Batal</button>
        <button class="btn btn-confirm" onclick={handleModalConfirm}>Hapus Semua</button>
      </div>
    </div>
  </div>
{/if}

<style>
  .navbar {
    background-color: var(--surface-color);
    box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
    position: sticky;
    top: 0;
    z-index: 100;
  }
  .nav-content {
    display: flex;
    justify-content: space-between;
    align-items: center;
    height: 4rem;
  }
  .logo {
    display: flex;
    align-items: center;
    gap: 0.5rem;
  }
  .logo h1 {
    font-size: 1.25rem;
    margin: 0;
    font-weight: 700;
    color: var(--primary-color);
  }
  .nav-links a {
    text-decoration: none;
    color: var(--text-color);
    margin-left: 1.5rem;
    font-weight: 500;
    transition: color 0.2s;
  }
  .nav-links a:hover {
    color: var(--primary-color);
  }
  
  .hero {
    display: grid;
    grid-template-columns: 1.2fr 1fr;
    gap: 3rem;
    align-items: center;
    margin: 3rem 0;
    padding: 3.5rem;
    background: linear-gradient(135deg, rgba(2, 132, 199, 0.06), rgba(56, 189, 248, 0.06));
    border-radius: 24px;
    border: 1px solid rgba(2, 132, 199, 0.12);
    position: relative;
    overflow: visible;
  }
  .hero-content {
    display: flex;
    flex-direction: column;
    align-items: flex-start;
    text-align: left;
  }
  .hero-badge {
    display: inline-flex;
    align-items: center;
    background: rgba(2, 132, 199, 0.1);
    color: var(--primary-color);
    font-size: 0.85rem;
    font-weight: 600;
    padding: 0.4rem 0.9rem;
    border-radius: 20px;
    margin-bottom: 1.5rem;
    letter-spacing: 0.5px;
  }
  .hero h2 {
    font-size: 2.85rem;
    font-weight: 800;
    line-height: 1.2;
    color: var(--text-color);
    margin-bottom: 1rem;
    margin-top: 0;
  }
  .hero p {
    font-size: 1.1rem;
    color: var(--text-muted);
    line-height: 1.6;
    margin-bottom: 2rem;
    max-width: 100%;
    margin-left: 0;
    margin-right: 0;
  }
  .hero-actions {
    display: flex;
    gap: 1rem;
    margin-bottom: 2.5rem;
    width: 100%;
  }
  .btn {
    display: inline-flex;
    align-items: center;
    justify-content: center;
    padding: 0.75rem 1.5rem;
    font-size: 1rem;
    font-weight: 600;
    border-radius: 10px;
    transition: all 0.2s ease;
    text-decoration: none;
  }
  .btn-primary-action {
    background: linear-gradient(135deg, var(--primary-color), var(--primary-hover));
    color: white;
    box-shadow: 0 4px 10px rgba(79, 70, 229, 0.2);
  }
  .btn-primary-action:hover {
    transform: translateY(-2px);
    box-shadow: 0 6px 15px rgba(79, 70, 229, 0.3);
  }
  .btn-secondary-action {
    background-color: var(--surface-color);
    color: var(--text-color);
    border: 1px solid var(--border-color);
  }
  .btn-secondary-action:hover {
    border-color: var(--primary-color);
    color: var(--primary-color);
    transform: translateY(-2px);
  }
  .hero-stats {
    display: flex;
    gap: 2.5rem;
    border-top: 1px solid var(--border-color);
    padding-top: 2rem;
    width: 100%;
  }
  .stat-item {
    display: flex;
    flex-direction: column;
  }
  .stat-number {
    font-size: 1.75rem;
    font-weight: 800;
    color: var(--primary-color);
    line-height: 1.2;
  }
  .stat-label {
    font-size: 0.85rem;
    color: var(--text-muted);
    font-weight: 500;
    margin-top: 0.25rem;
  }
  .hero-visual {
    position: relative;
    display: flex;
    justify-content: center;
    align-items: center;
    width: 100%;
  }
  .image-wrapper {
    position: relative;
    width: 100%;
    max-width: 420px;
  }
  .hero-image {
    width: 100%;
    height: auto;
    border-radius: 20px;
    box-shadow: 0 15px 30px rgba(0, 0, 0, 0.08), 0 5px 15px rgba(0, 0, 0, 0.04);
    border: 1px solid rgba(255, 255, 255, 0.6);
  }
  .floating-card {
    position: absolute;
    background: rgba(255, 255, 255, 0.95);
    backdrop-filter: blur(10px);
    border: 1px solid rgba(255, 255, 255, 0.5);
    border-radius: 14px;
    padding: 0.6rem 1rem;
    display: flex;
    align-items: center;
    gap: 0.6rem;
    box-shadow: 0 8px 16px rgba(0, 0, 0, 0.06);
    animation: float 6s ease-in-out infinite;
  }
  .floating-card h4 {
    margin: 0;
    font-size: 0.8rem;
    font-weight: 700;
    color: var(--text-color);
  }
  .floating-card p {
    margin: 0;
    font-size: 0.7rem;
    color: var(--text-muted);
  }
  .floating-card .icon {
    font-size: 1.1rem;
    padding: 0.3rem;
    background: rgba(2, 132, 199, 0.1);
    border-radius: 8px;
    line-height: 1;
  }
  .card-1 {
    top: 10%;
    left: -12%;
    animation-delay: 0s;
  }
  .card-2 {
    bottom: 12%;
    right: -8%;
    animation-delay: 3s;
  }
  @keyframes float {
    0%, 100% {
      transform: translateY(0);
    }
    50% {
      transform: translateY(-8px);
    }
  }

  .content-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 2rem;
    align-items: start;
  }

  .footer {
    margin-top: 4rem;
    padding: 2rem 0;
    background-color: var(--surface-color);
    text-align: center;
    color: var(--text-muted);
    border-top: 1px solid var(--border-color);
  }

  @media (max-width: 992px) {
    .hero {
      grid-template-columns: 1fr;
      padding: 2.5rem;
      gap: 2.5rem;
    }
    .hero-content {
      align-items: center;
      text-align: center;
    }
    .hero p {
      max-width: 600px;
    }
    .hero-actions {
      justify-content: center;
    }
    .hero-stats {
      justify-content: center;
    }
    .card-1 {
      left: 0;
    }
    .card-2 {
      right: 0;
    }
  }

  @media (max-width: 768px) {
    .content-grid {
      grid-template-columns: 1fr;
    }
    .hero h2 {
      font-size: 2.2rem;
    }
    .hero-stats {
      flex-wrap: wrap;
      gap: 1.5rem 2rem;
    }
    .floating-card {
      display: none;
    }
  }

  .history-section {
    margin-top: 3rem;
    padding: 2rem;
  }
  .history-header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 1.5rem;
    gap: 1rem;
  }
  .history-header h2 {
    margin: 0;
    font-size: 1.75rem;
  }
  .history-header .subtitle {
    margin: 0.25rem 0 0;
    color: var(--text-muted);
  }
  .btn-danger-outline {
    background-color: transparent;
    color: #ef4444;
    border: 1px solid rgba(239, 68, 68, 0.2);
    padding: 0.5rem 1rem;
    font-size: 0.9rem;
    font-weight: 600;
    border-radius: 8px;
    cursor: pointer;
    transition: all 0.2s ease;
  }
  .btn-danger-outline:hover {
    background-color: rgba(239, 68, 68, 0.05);
    border-color: #ef4444;
  }
  .table-responsive {
    width: 100%;
    overflow-x: auto;
    border-radius: 12px;
    border: 1px solid var(--border-color);
  }
  .history-table {
    width: 100%;
    border-collapse: collapse;
    text-align: left;
    font-size: 0.95rem;
  }
  .history-table th {
    background-color: var(--bg-color);
    padding: 1rem;
    font-weight: 600;
    color: var(--text-muted);
    border-bottom: 1px solid var(--border-color);
  }
  .history-table td {
    padding: 1rem;
    border-bottom: 1px solid var(--border-color);
    color: var(--text-color);
  }
  .history-table tr:last-child td {
    border-bottom: none;
  }
  .font-semibold {
    font-weight: 600;
  }
  .font-bold {
    font-weight: 700;
  }
  .text-danger {
    color: #ef4444;
  }
  .text-success {
    color: #10b981;
  }
  .badge {
    display: inline-block;
    padding: 0.25rem 0.6rem;
    border-radius: 99px;
    font-size: 0.75rem;
    font-weight: 700;
  }
  .badge.silver { background: #e2e8f0; color: #475569; }
  .badge.gold { background: #fef08a; color: #854d0e; }
  .badge.platinum { background: #e0e7ff; color: #3730a3; }
  
  .category-tag {
    display: inline-block;
    background: rgba(2, 132, 199, 0.05);
    color: var(--primary-color);
    padding: 0.2rem 0.5rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 500;
    text-transform: capitalize;
  }
  .duration-info {
    display: flex;
    flex-direction: column;
    gap: 0.15rem;
    font-size: 0.85rem;
  }
  .delay-tag {
    color: #ef4444;
    font-weight: 600;
  }
  .ontime-tag {
    color: #10b981;
    font-weight: 600;
  }
  .member-status-tag {
    display: inline-block;
    padding: 0.2rem 0.5rem;
    border-radius: 6px;
    font-size: 0.8rem;
    font-weight: 600;
  }
  .member-status-tag.aktif {
    background-color: rgba(16, 185, 129, 0.1);
    color: #10b981;
  }
  .member-status-tag.suspend {
    background-color: rgba(239, 68, 68, 0.1);
    color: #ef4444;
  }
  .btn-icon {
    background: transparent;
    border: none;
    cursor: pointer;
    font-size: 1.1rem;
    padding: 0.25rem;
    border-radius: 6px;
    transition: background-color 0.2s;
  }
  .btn-icon:hover {
    background-color: rgba(239, 68, 68, 0.08);
  }

  /* Modal Confirmation Styles */
  .modal-backdrop {
    position: fixed;
    top: 0;
    left: 0;
    width: 100vw;
    height: 100vh;
    background-color: rgba(15, 23, 42, 0.3);
    backdrop-filter: blur(4px);
    display: flex;
    justify-content: center;
    align-items: center;
    z-index: 1000;
    animation: fadeIn 0.2s ease-out;
  }
  .modal-card {
    max-width: 400px;
    width: 90%;
    padding: 2rem;
    text-align: center;
    box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
    animation: scaleIn 0.2s ease-out;
  }
  .modal-icon {
    font-size: 3rem;
    margin-bottom: 1rem;
  }
  .modal-card h3 {
    margin-top: 0;
    font-size: 1.5rem;
    color: var(--text-color);
    margin-bottom: 0.75rem;
  }
  .modal-card p {
    color: var(--text-muted);
    font-size: 0.95rem;
    line-height: 1.5;
    margin-bottom: 1.5rem;
  }
  .modal-actions {
    display: flex;
    gap: 1rem;
    justify-content: center;
  }
  .modal-actions .btn {
    padding: 0.6rem 1.2rem;
    border-radius: 8px;
    font-size: 0.95rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s ease;
  }
  .btn-cancel {
    background-color: var(--bg-color);
    color: var(--text-color);
    border: 1px solid var(--border-color);
  }
  .btn-cancel:hover {
    background-color: var(--primary-light);
    border-color: var(--primary-color);
    color: var(--primary-color);
  }
  .btn-confirm {
    background-color: #ef4444;
    color: white;
    border: none;
  }
  .btn-confirm:hover {
    background-color: #dc2626;
    transform: translateY(-1px);
    box-shadow: 0 4px 6px rgba(239, 68, 68, 0.2);
  }

  @keyframes scaleIn {
    from { transform: scale(0.95); opacity: 0; }
    to { transform: scale(1); opacity: 1; }
  }
</style>