// Run with: node verify_constructive_lift.mjs
// Finite check of the explicit five-to-seven-copy candidate induction.
function mod(value, prime) {
    const residue = value % prime;
    return residue < 0 ? residue + prime : residue;
}

function powerMod(value, exponent, prime) {
    let power = 1;
    let base = mod(value, prime);
    while (exponent > 0) {
        if (exponent % 2) power = power * base % prime;
        base = base * base % prime;
        exponent = Math.floor(exponent / 2);
    }
    return power;
}

function ternaryDigits(index, copies) {
    const digits = new Uint8Array(copies);
    for (let i = copies - 1; i >= 0; i--) {
        digits[i] = index % 3;
        index = Math.floor(index / 3);
    }
    return digits;
}

function entry(row, column, weights) {
    let word = 0;
    let sign = 1;
    for (let i = 0; i < row.length; i++) {
        if (row[i] === column[i]) return 0;
        word = 3 * word + row[i] + column[i] - 1;
        if (row[i] > column[i]) sign = -sign;
    }
    return sign * weights[word];
}

// Factor-word digits 0,1,2 represent A01,A02,A12 in that order.
const kWeights = [1, 0, 0, 0, 1, 0, 0, 0, 1];
const couplings = [
    ["22222", "00", 1], ["11111", "01", 1],
    ["22221", "10", -1], ["11112", "11", 1]
];

const baseWeights = Array.from({length: 243}, (_, j) => powerMod(j + 1, 7, 251));

function liftWeights(t) {
    const weights = baseWeights.flatMap(c => kWeights.map(k => c * k));
    for (const [prefix, suffix, sign] of couplings) {
        weights[parseInt(prefix + suffix, 3)] += t * sign;
    }
    return weights;
}

function principalMinor(weights, copies, prime) {
    const dimension = 3 ** copies;
    const digits = Array.from({length: dimension}, (_, i) => ternaryDigits(i, copies));
    const matrix = Array.from({length: dimension - 1}, () => new Int32Array(dimension - 1));
    for (let i = 0; i < dimension; i++) {
        for (let j = i; j < dimension; j++) {
            const value = entry(digits[i], digits[j], weights);
            if (value !== -entry(digits[j], digits[i], weights)) throw Error("Skew check failed");
            if (j < dimension - 1) matrix[i][j] = mod(value, prime);
        }
    }
    return matrix;
}

function localMatrix(digits, weights) {
    return digits.map(row => digits.map(column => entry(row, column, weights)));
}

function dot(left, right) {
    return left.reduce((sum, value, i) => sum + value * right[i], 0);
}

function singleton(length, label, value) {
    const weights = Array(length).fill(0);
    weights[parseInt(label, 3)] = value;
    return weights;
}

// At t = p, divide each of the last eight adapted rows and columns by t.
// All entries are integral and the determinant is the original one divided
// by t^16. Reduction modulo p removes the term tD in the complement block.
function scaledKernelMinor(prime) {
    const dimension = 243;
    const five = Array.from({length: dimension}, (_, i) => ternaryDigits(i, 5));
    const two = Array.from({length: 9}, (_, i) => ternaryDigits(i, 2));
    const base = localMatrix(five, baseWeights);
    const k = localMatrix(two, kWeights);
    const kernel = five.map((digits, index) => {
        const sign = digits.reduce((value, digit) => digit === 1 ? -value : value, 1);
        return sign * baseWeights[dimension - 1 - index];
    });
    if (kernel[dimension - 1] !== 1 || base.some(row => dot(row, kernel) !== 0)) {
        throw Error("Integer kernel check failed");
    }
    const vectors = [];
    const blocks = [];
    for (const [word, suffix, sign] of couplings) {
        const factor = localMatrix(five, singleton(dimension, word, sign));
        vectors.push(factor.map(row => dot(row, kernel)));
        blocks.push(localMatrix(two, singleton(9, suffix, 1)));
    }
    const end = 9 * (dimension - 1);
    const matrix = Array.from({length: end + 8}, () => new Int32Array(end + 8));
    for (let i = 0; i < end; i++) {
        const row = Math.floor(i / 9);
        const a = i % 9;
        for (let j = i + 1; j < end; j++) {
            matrix[i][j] = mod(base[row][Math.floor(j / 9)] * k[a][j % 9], prime);
        }
        for (let b = 0; b < 8; b++) {
            let value = 0;
            for (let h = 0; h < 4; h++) value += vectors[h][row] * blocks[h][a][b];
            matrix[i][end + b] = mod(value, prime);
        }
    }
    return matrix;
}

// Paired skew elimination uses the upper triangle of its input in place.
function pfaffian(matrix, prime) {
    const order = matrix.length;
    const inverse = Array.from({length: prime}, (_, i) => powerMod(i, prime - 2, prime));
    let product = 1;
    function read(i, j) {
        return i < j ? matrix[i][j] : -matrix[j][i];
    }
    function write(i, j, value) {
        if (i < j) matrix[i][j] = mod(value, prime);
        else matrix[j][i] = mod(-value, prime);
    }
    function transposePair(x, y) {
        for (let i = 0; i < order; i++) {
            if (i === x || i === y) continue;
            const left = read(x, i);
            const right = read(y, i);
            write(x, i, right);
            write(y, i, left);
        }
        matrix[x][y] = mod(-matrix[x][y], prime);
    }
    for (let k = 0; k < order; k += 2) {
        let column = k + 1;
        while (column < order && !matrix[k][column]) column++;
        if (column === order) return 0;
        if (column !== k + 1) {
            transposePair(k + 1, column);
            product = mod(-product, prime);
        }
        const first = matrix[k], second = matrix[k + 1];
        const pivot = first[k + 1];
        product = product * pivot % prime;
        for (let i = k + 2; i < order; i++) {
            const a = mod(-first[i] * inverse[pivot], prime);
            const b = second[i] * inverse[pivot] % prime;
            if (!a && !b) continue;
            const row = matrix[i];
            for (let j = i + 1; j < order; j++) row[j] = (row[j] + a * second[j] + b * first[j]) % prime;
        }
    }
    return product;
}

function verify() {
    const prime = 101;
    const pf5 = pfaffian(principalMinor(baseWeights, 5, prime), prime);
    const det5 = pf5 * pf5 % prime;
    const directPf = pfaffian(principalMinor(liftWeights(prime), 7, 103), 103);
    const scaledPf = pfaffian(scaledKernelMinor(prime), prime);
    const predictedUnit = powerMod(2, 238, prime) * powerMod(det5, 9, prime) % prime;
    const output = {
        base_mod_101: {pf: pf5, det: det5},
        lift_mod_103: {t: 101, pf: directPf, det: directPf * directPf % 103},
        scaled_lift_mod_101: {t: 101, pf: scaledPf, det: scaledPf * scaledPf % prime,
                             predicted_determinant: predictedUnit}
    };
    if (pf5 !== 8 || directPf !== 87 || scaledPf !== 82 || predictedUnit !== 58 ||
        output.scaled_lift_mod_101.det !== predictedUnit) {
        throw Error("Unexpected explicit-lift residues: " + JSON.stringify(output));
    }
    return output;
}

console.log(JSON.stringify(verify(), null, 2));
