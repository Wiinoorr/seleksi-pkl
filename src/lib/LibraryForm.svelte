<script>
  /**
   * @type {{ books?: any[], onSubmit?: (detail: any) => void }}
   */
  let { books = [], onSubmit } = $props();

  let nama = $state('');
  let status = $state('silver');
  let judulBuku = $state('');
  let kategori = $state('fiksi');
  let hariPinjam = $state(19);
  let hariSeharusnya = $state(27);
  let hariAktual = $state(41);

  function handleBookChange() {
    const selectedBook = books.find(b => b.title === judulBuku);
    if (selectedBook) {
      const catMap = {
        "Fiksi": "fiksi",
        "Non-Fiksi": "nonfiksi",
        "Referensi": "referensi"
      };
      kategori = catMap[selectedBook.category] || 'fiksi';
    }
  }

  function hitungDenda() {
    let keterlambatan = hariAktual - hariSeharusnya;
    if (keterlambatan < 0) keterlambatan = 0;

    let dendaPerHari = 0;
    if (status === 'silver') dendaPerHari = 5000;
    else if (status === 'gold') dendaPerHari = 3000;

    let totalDenda = keterlambatan * dendaPerHari;

    if (keterlambatan > 0 && kategori === 'referensi') {
      totalDenda += totalDenda * 0.5;
    }

    let statusMember = totalDenda > 100000 ? 'Suspend' : 'Aktif';

    if (onSubmit) {
      onSubmit({
        nama,
        status,
        judulBuku,
        kategori,
        hariPinjam,
        hariSeharusnya,
        hariAktual,
        keterlambatan,
        dendaPerHari,
        totalDenda,
        statusMember
      });
    }
    
    // Reset form after submit
    nama = '';
    judulBuku = '';
    kategori = 'fiksi';
  }
</script>

<div class="card form-container">
  <h2>📝 Form Peminjaman</h2>
  <form onsubmit={(e) => { e.preventDefault(); hitungDenda(); }}>
    <div class="form-group">
      <label for="nama">Nama Peminjam</label>
      <input type="text" id="nama" bind:value={nama} required placeholder="Masukkan nama Anda" />
    </div>

    <div class="form-group">
      <label for="status">Status Member</label>
      <select id="status" bind:value={status}>
        <option value="silver">Silver</option>
        <option value="gold">Gold</option>
        <option value="platinum">Platinum</option>
      </select>
    </div>

    <div class="form-group">
      <label for="judul">Judul Buku</label>
      <select id="judul" bind:value={judulBuku} onchange={handleBookChange} required>
        <option value="" disabled selected>Pilih Buku...</option>
        {#each books as book}
          <option value={book.title} disabled={!book.available}>
            {book.title} ({book.category}) {!book.available ? ' - [Dipinjam]' : ''}
          </option>
        {/each}
      </select>
    </div>

    <div class="form-group">
      <label for="kategori">Kategori Buku</label>
      <select id="kategori" bind:value={kategori} disabled>
        <option value="fiksi">Fiksi</option>
        <option value="nonfiksi">Non-Fiksi</option>
        <option value="referensi">Referensi</option>
      </select>
      <small class="helper-text">Kategori otomatis disesuaikan dengan buku yang dipilih.</small>
    </div>
    
    <!-- Input Hari Khusus Simulasi Python -->
    <div class="date-group">
      <div class="form-group">
        <label for="hariPinjam">Hari Pinjam</label>
        <input type="number" id="hariPinjam" bind:value={hariPinjam} required />
      </div>
      <div class="form-group">
        <label for="hariSeharusnya">Harus Kembali</label>
        <input type="number" id="hariSeharusnya" bind:value={hariSeharusnya} required />
      </div>
      <div class="form-group">
        <label for="hariAktual">Aktual Kembali</label>
        <input type="number" id="hariAktual" bind:value={hariAktual} required />
      </div>
    </div>

    <button type="submit" class="btn-primary">Kirim Data Peminjaman</button>
  </form>
</div>

<style>
  .form-container {
    padding: 2rem;
  }
  h2 {
    margin-top: 0;
    margin-bottom: 1.5rem;
    color: var(--text-color);
  }
  .form-group {
    margin-bottom: 1rem;
    display: flex;
    flex-direction: column;
    text-align: left;
  }
  .date-group {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 1rem;
    margin-bottom: 1rem;
  }
  label {
    margin-bottom: 0.5rem;
    font-weight: 600;
    color: var(--text-muted);
  }
  input, select {
    padding: 0.75rem;
    border: 1px solid var(--border-color);
    border-radius: 8px;
    font-family: inherit;
    font-size: 1rem;
    background-color: var(--bg-color);
    color: var(--text-color);
    transition: all 0.3s ease;
  }
  input:focus, select:focus {
    outline: none;
    border-color: var(--primary-color);
    box-shadow: 0 0 0 3px rgba(2, 132, 199, 0.2);
  }
  .helper-text {
    font-size: 0.75rem;
    color: var(--text-muted);
    margin-top: 0.25rem;
  }
  .btn-primary {
    width: 100%;
    padding: 1rem;
    background: linear-gradient(135deg, var(--primary-color), var(--primary-hover));
    color: white;
    border: none;
    border-radius: 8px;
    font-size: 1.1rem;
    font-weight: 600;
    cursor: pointer;
    transition: transform 0.2s, box-shadow 0.2s;
    margin-top: 1rem;
  }
  .btn-primary:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(79, 70, 229, 0.3);
  }
  .btn-primary:active {
    transform: translateY(0);
  }
  
  @media (max-width: 600px) {
    .date-group {
      grid-template-columns: 1fr;
    }
  }
</style>
