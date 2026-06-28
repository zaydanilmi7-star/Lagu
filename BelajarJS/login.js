const readline = require("readline");

const rl = readline.createInterface({
    input: process.stdin,
    output: process.stdout
});

rl.question("Masukkan Username: ", function(username) {

    rl.question("Masukkan Password: ", function(password) {

        if (
            username === "Jidan" &&
            password === "Jidan1234"
        ) {

            console.log("\nLogin Berhasil");
            console.log("Selamat Datang Jidan!");

        } else {

            console.log("\nLogin Gagal");

        }

        rl.close();

    });

});