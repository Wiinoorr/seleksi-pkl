<script>
  /**
   * @type {{ reportData?: any }}
   */
  let { reportData = null } = $props();

  function formatRupiah(number) {
    return new Intl.NumberFormat('id-ID', { style: 'currency', currency: 'IDR' }).format(number);
  }
</script>

{#if reportData}
  <div class="card report-container fade-in">
    <h2>📊 Laporan Peminjaman</h2>
    
    <div class="report-grid">
      <div class="report-item">
        <span class="label">Nama Peminjam</span>
        <span class="value">{reportData.nama}</span>
      </div>
      <div class="report-item">
        <span class="label">Status Member</span>
        <span class="badge {reportData.status}">{reportData.status.toUpperCase()}</span>
      </div>
      <div class="report-item">
        <span class="label">Judul Buku</span>
        <span class="value">{reportData.judulBuku}</span>
      </div>
      <div class="report-item">
        <span class="label">Kategori</span>
        <span class="value">{reportData.kategori.toUpperCase()}</span>
      </div>
    </div>

    <hr />

    <div class="report-grid">
      <div class="report-item">
        <span class="label">Tanggal Pinjam</span>
        <span class="value">Hari ke-{reportData.hariPinjam}</span>
      </div>
      <div class="report-item">
        <span class="label">Seharusnya Kembali</span>
        <span class="value">Hari ke-{reportData.hariSeharusnya}</span>
      </div>
      <div class="report-item">
        <span class="label">Aktual Kembali</span>
        <span class="value">Hari ke-{reportData.hariAktual}</span>
      </div>
      <div class="report-item">
        <span class="label">Keterlambatan</span>
        <span class="value {reportData.keterlambatan > 0 ? 'text-danger' : 'text-success'}">
          {reportData.keterlambatan} Hari
        </span>
      </div>
    </div>

    <div class="denda-box">
      <div class="denda-header">Total Denda</div>
      <div class="denda-amount {reportData.totalDenda > 0 ? 'text-danger' : 'text-success'}">
        {reportData.totalDenda > 0 ? formatRupiah(reportData.totalDenda) : 'Gratis'}
      </div>
      {#if reportData.keterlambatan > 0}
        <small class="denda-detail">
          ({reportData.keterlambatan} hari x {formatRupiah(reportData.dendaPerHari)})
          {#if reportData.kategori === 'referensi'}
            + 50% denda buku referensi
          {/if}
        </small>
      {/if}
    </div>

    <div class="status-member-box">
      Status Member Anda Saat Ini: 
      <strong class="{reportData.statusMember === 'Suspend' ? 'text-danger' : 'text-success'}">
        {reportData.statusMember}
      </strong>
    </div>
  </div>
{:else}
  <div class="card empty-state">
    <div class="icon">📄</div>
    <p>Isi formulir peminjaman di sebelah kiri untuk melihat laporan.</p>
  </div>
{/if}

<style>
  .report-container {
    padding: 2rem;
  }
  .empty-state {
    padding: 4rem 2rem;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    text-align: center;
    color: var(--text-muted);
  }
  .empty-state .icon {
    font-size: 3rem;
    margin-bottom: 1rem;
    opacity: 0.5;
  }
  h2 {
    margin-top: 0;
    margin-bottom: 1.5rem;
    color: var(--text-color);
  }
  .report-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 1.5rem;
    margin-bottom: 1.5rem;
  }
  .report-item {
    display: flex;
    flex-direction: column;
    text-align: left;
  }
  .label {
    font-size: 0.85rem;
    color: var(--text-muted);
    margin-bottom: 0.25rem;
    text-transform: uppercase;
    letter-spacing: 0.5px;
  }
  .value {
    font-weight: 600;
    font-size: 1.1rem;
    color: var(--text-color);
  }
  hr {
    border: none;
    border-top: 1px solid var(--border-color);
    margin: 1.5rem 0;
  }
  .badge {
    display: inline-block;
    padding: 0.25rem 0.75rem;
    border-radius: 99px;
    font-size: 0.85rem;
    font-weight: 700;
    width: fit-content;
  }
  .silver { background: #e2e8f0; color: #475569; }
  .gold { background: #fef08a; color: #854d0e; }
  .platinum { background: #e0e7ff; color: #3730a3; }
  
  .text-danger { color: #ef4444; }
  .text-success { color: #10b981; }

  .denda-box {
    background-color: var(--bg-color);
    border-radius: 12px;
    padding: 1.5rem;
    text-align: center;
    margin-top: 2rem;
    border: 1px solid var(--border-color);
  }
  .denda-header {
    font-size: 1rem;
    color: var(--text-muted);
    margin-bottom: 0.5rem;
  }
  .denda-amount {
    font-size: 2.5rem;
    font-weight: 800;
  }
  .denda-detail {
    display: block;
    margin-top: 0.5rem;
    color: var(--text-muted);
  }
  .status-member-box {
    margin-top: 1.5rem;
    text-align: center;
    padding: 1rem;
    border-radius: 8px;
    background-color: rgba(2, 132, 199, 0.05);
    font-weight: 500;
  }

  .fade-in {
    animation: fadeIn 0.5s ease-in-out;
  }
  @keyframes fadeIn {
    from { opacity: 0; transform: translateY(10px); }
    to { opacity: 1; transform: translateY(0); }
  }
  
  @media (max-width: 600px) {
    .report-grid {
      grid-template-columns: 1fr;
      gap: 1rem;
    }
  }
</style>
