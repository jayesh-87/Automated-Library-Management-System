const { randomUUID } = require("node:crypto");
const { test, expect } = require("@playwright/test");

function uniqueId() {
  return randomUUID();
}

async function createBook(request, totalCopies = 1) {
  const response = await request.post("/books/", {
    data: {
      title: `Playwright Test Book ${uniqueId()}`,
      author: "Test Author",
      isbn: uniqueId(),
      total_copies: totalCopies,
    },
  });
  expect(response.status()).toBe(200);
  return response.json();
}

async function createUser(request) {
  const user = {
    name: "Playwright Test User",
    membership_id: uniqueId(),
  };
  const response = await request.post("/users/", {
    data: user,
  });
  expect(response.status()).toBe(200);
  const users = await (await request.get("/users/")).json();
  const createdUser = users.find(
    (candidate) => candidate.membership_id === user.membership_id
  );
  expect(createdUser).toBeDefined();
  return {
    ...user,
    ...createdUser,
  };
}

test("serves the API documentation and registered routes", async ({ request }) => {
  const docsResponse = await request.get("/docs");
  expect(docsResponse.status()).toBe(200);

  const schemaResponse = await request.get("/openapi.json");
  expect(schemaResponse.status()).toBe(200);
  const schema = await schemaResponse.json();
  expect(schema.paths).toHaveProperty("/books/");
  expect(schema.paths).toHaveProperty("/users/");
  expect(schema.paths).toHaveProperty("/library/borrow/");
  expect(schema.paths).toHaveProperty("/reports/stats");
});

test("creates, lists, rejects duplicate ISBNs, and deletes books", async ({
  request,
}) => {
  const book = {
    title: `Playwright Test Book ${uniqueId()}`,
    author: "Test Author",
    isbn: uniqueId(),
    total_copies: 2,
  };

  const createResponse = await request.post("/books/", { data: book });
  expect(createResponse.status()).toBe(200);
  const created = await createResponse.json();
  expect(created.message).toBe("Book added successfully");

  const duplicateResponse = await request.post("/books/", { data: book });
  expect(duplicateResponse.status()).toBe(400);

  const listResponse = await request.get("/books/");
  expect(listResponse.status()).toBe(200);
  const books = await listResponse.json();
  expect(books).toEqual(
    expect.arrayContaining([
      expect.objectContaining({
        id: created.id,
        title: book.title,
        isbn: book.isbn,
      }),
    ])
  );

  const deleteResponse = await request.delete(`/books/${created.id}`);
  expect(deleteResponse.status()).toBe(200);
  expect((await deleteResponse.json()).message).toBe(
    "Book deleted successfully"
  );

  const missingResponse = await request.delete(`/books/${created.id}`);
  expect(missingResponse.status()).toBe(404);
});

test("registers and lists users and rejects duplicate membership IDs", async ({
  request,
}) => {
  const user = {
    name: "Playwright Test User",
    membership_id: uniqueId(),
  };

  const createResponse = await request.post("/users/", { data: user });
  expect(createResponse.status()).toBe(200);
  expect((await createResponse.json()).message).toBe(
    "User registered successfully"
  );

  const duplicateResponse = await request.post("/users/", { data: user });
  expect(duplicateResponse.status()).toBe(400);

  const listResponse = await request.get("/users/");
  expect(listResponse.status()).toBe(200);
  expect(await listResponse.json()).toEqual(
    expect.arrayContaining([
      expect.objectContaining({
        name: user.name,
        membership_id: user.membership_id,
      }),
    ])
  );
});

test("borrows and returns a book, and rejects unavailable books", async ({
  request,
}) => {
  const book = await createBook(request);
  const user = await createUser(request);
  const secondUser = await createUser(request);

  const borrowResponse = await request.post("/library/borrow/", {
    data: { user_id: user.id, book_id: book.id },
  });
  expect(borrowResponse.status()).toBe(200);
  const borrow = await borrowResponse.json();
  expect(borrow).toMatchObject({
    user_id: user.id,
    book_id: book.id,
    fine_amount: 0,
    return_date: null,
  });
  const expectedDueDate = new Date(`${borrow.borrow_date}T00:00:00Z`);
  expectedDueDate.setUTCDate(expectedDueDate.getUTCDate() + 14);
  expect(borrow.due_date).toBe(expectedDueDate.toISOString().slice(0, 10));

  const booksAfterBorrow = await (await request.get("/books/")).json();
  expect(
    booksAfterBorrow.find((candidate) => candidate.id === book.id)
      .available_copies
  ).toBe(0);

  const unavailableResponse = await request.post("/library/borrow/", {
    data: { user_id: secondUser.id, book_id: book.id },
  });
  expect(unavailableResponse.status()).toBe(400);

  const returnResponse = await request.post(
    `/library/borrow/return/${borrow.id}`
  );
  expect(returnResponse.status()).toBe(200);
  const returned = await returnResponse.json();
  expect(returned.return_date).not.toBeNull();
  expect(returned.fine_amount).toBe(0);

  const booksAfterReturn = await (await request.get("/books/")).json();
  expect(
    booksAfterReturn.find((candidate) => candidate.id === book.id)
      .available_copies
  ).toBe(1);

  const repeatedReturnResponse = await request.post(
    `/library/borrow/return/${borrow.id}`
  );
  expect(repeatedReturnResponse.status()).toBe(404);
});

test("returns valid report data and rejects invalid book input", async ({
  request,
}) => {
  const statsResponse = await request.get("/reports/stats");
  expect(statsResponse.status()).toBe(200);
  const stats = await statsResponse.json();
  expect(stats).toEqual(
    expect.objectContaining({
      total_books: expect.any(Number),
      total_users: expect.any(Number),
      active_borrows: expect.any(Number),
      total_fines_collected: expect.any(Number),
    })
  );

  const overdueResponse = await request.get("/reports/overdue");
  expect(overdueResponse.status()).toBe(200);
  expect(await overdueResponse.json()).toEqual(expect.any(Array));

  const invalidBookResponse = await request.post("/books/", {
    data: { title: "Incomplete book" },
  });
  expect(invalidBookResponse.status()).toBe(422);
});
