use std::fs;
use std::collections::HashMap;

fn main() {
    let data = fs::read_to_string("1.in").expect("could not open input!");
    let mut counts: HashMap<i32, i32> = HashMap::new();
    for line in data.lines() {
        let i = line.parse().unwrap();
        let c = counts.entry(i).or_insert(0);
        *c += 1;
    }

    let mut order: Vec<[i32;2]> = std::vec::Vec::new();
    for (value, count) in counts { order.push([count, value]); }
    order.sort();

    let part1 = order[order.len() - 1][1] * order[order.len() - 2][1] * order[order.len() - 3][1];
    let part2 = order[0][1] * order[1][1] * order[2][1];
    println!("part 1: {part1}");
    println!("part 2: {part2}");
}

