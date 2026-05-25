<script>
  /**
   * @type {{ books?: any[] }}
   */
  let { books = [] } = $props();
</script>

<div class="card book-list-container">
  <h2>📚 Daftar Buku Tersedia</h2>
  <p class="subtitle">Buku yang tersedia di perpustakaan saat ini.</p>

  <div class="book-grid">
    {#each books as book}
      <div class="book-card {book.available ? '' : 'unavailable'}">
        <div class="book-icon">📖</div>
        <div class="book-info">
          <h3>{book.title}</h3>
          <span class="category">{book.category}</span>
        </div>
        <div class="status">
          {#if book.available}
            <span class="badge available">Tersedia</span>
          {:else}
            <span class="badge borrowed">Dipinjam</span>
          {/if}
        </div>
      </div>
    {/each}
  </div>
</div>

<style>
  .book-list-container {
    padding: 2rem;
    margin-top: 2rem;
  }
  h2 {
    margin-top: 0;
    margin-bottom: 0.5rem;
    color: var(--text-color);
  }
  .subtitle {
    color: var(--text-muted);
    margin-bottom: 1.5rem;
  }
  .book-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(250px, 1fr));
    gap: 1rem;
  }
  .book-card {
    display: flex;
    align-items: center;
    padding: 1rem;
    border-radius: 12px;
    border: 1px solid var(--border-color);
    background-color: var(--bg-color);
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .book-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.05);
  }
  .book-card.unavailable {
    opacity: 0.6;
  }
  .book-icon {
    font-size: 2rem;
    margin-right: 1rem;
  }
  .book-info {
    flex: 1;
  }
  .book-info h3 {
    margin: 0;
    font-size: 1rem;
    color: var(--text-color);
  }
  .category {
    font-size: 0.8rem;
    color: var(--text-muted);
  }
  .badge {
    font-size: 0.7rem;
    padding: 0.2rem 0.5rem;
    border-radius: 4px;
    font-weight: 600;
  }
  .available { background: #d1fae5; color: #065f46; }
  .borrowed { background: #fee2e2; color: #991b1b; }
</style>
